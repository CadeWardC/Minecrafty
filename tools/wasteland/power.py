"""Electricity, shared by both editions: machines, numbers and shapes. Power is in watts, a battery bank holds watt-seconds.
A cable joins two machines (up to REACH blocks). Fences touching each other carry power too, and so does a line of belts, elevators, sorters and unloaders. Everything joined together is one network."""
import random
from PIL import Image, ImageDraw

REACH = 16                  # blocks a cable spans
CHEW = 8                    # bites a cable takes. A zombie that is after somebody bites every 2 seconds
BITE = 2.1                  # blocks above its feet, and AROUND sideways: hang cables higher and they are safe
AROUND = 1.3
CAN = 600                   # seconds a generator runs on one fuel can
TANK = 4 * CAN
BANK = 12000                # what a full battery bank holds: 20 W for 10 minutes, about a night
BACK = 600                  # a network that ran dry comes back once its banks hold this much
NOISE = dict(range=32, every=10, most=3)          # a running generator: every 10 seconds up to 3 zombies this close go after whoever is near
FENCE = dict(damage=3, range=1.35, stun=40)        # once a second for each zombie. Stun in ticks
LIGHT = dict(middle=8, range=7)                   # the spotlight slows what is in a ball this far in front of it, this wide
TREAD = dict(last=600, range=.95)                 # a zombie that steps on a treadmill is stuck there and runs for this many seconds
# When there is not enough power, a fuse box gives it out group by group. Tapping it changes the order
GROUPS = dict(guard="defenses", light="lamps", work="machines")
ORDERS = (("guard", "light", "work"), ("light", "guard", "work"), ("work", "guard", "light"))
GATE = dict(near=5, car=14)                       # it opens for people this close, or this far away in a car. Every half second
ALARM = dict(range=48, lead=30, near=24, every=5) # it calls hordes this many seconds early for people this close, and rings when a zombie that hunts somebody is this near
SENSE = dict(range=12, hold=10)                       # a motion sensor sees this far. Sensors let power through for this many seconds after the last zombie
SENSORS = ("tripwire", "motion")
BELTS = ("conveyor", "elevator"); BELT = dict(speed=.2, lift=.25, look=40)      # blocks a tick along and up. Players who look down this far go down
# Sorters: every side is a way in until something is told to go out there. How many different items each kind can tell apart
SORTS = dict(sorter=3, sorter_pro=9); FEEDS = ("unloader",)
LINE = (*BELTS, *SORTS, *FEEDS)      # these share power with each other where they touch, also one step up or down. One cable to any of them is enough. Belts use none
SIDES = ("south", "west", "north", "east"); OUT = ((0, 1), (-1, 0), (0, -1), (1, 0))      # the same order as the way a belt faces
AMMO = dict(range=8, times=2)                     # what a powered bench this close does for the Ammo tab
LIFT = dict(range=5, fix=3, pump=10)              # health a second for a vehicle that stands still, and seconds it takes to pump a can
CHARGER = dict(range=5, time=180)                 # fills an empty battery in this many seconds, whatever is parked this close
PUMP = dict(range=4, most=8, start=(2, 5), every=180)      # a ruined gas station: cans in it at most and when it is found. With power another one comes up every so many seconds
MEDIC = dict(range=4, effect=("regeneration", 1, 60))        # a medical station: everybody this close gets half a heart back about once a second
REFINE_TIME = 8; REFINE = (("crude_oil", 1, "fuel_can", 1), ("coal", 8, "fuel_can", 1))
PLASTIC = 4; PLASTIC_FROM = "crude_oil"           # a refinery makes plastic too, but only from oil
CANNED = ("coal",)                                # these come without a can, so every batch needs an Empty Can as well
OIL = dict(needs={"steel": 12, "engine": 1}, most=8, every=120)      # what rebuilds the pump at an oil rig, cans of oil it holds, and seconds for each while it has power
CRUSH_TIME = 3                                    # seconds for each
CRUSH = (("raw_iron", 1, "metal_dust", 2), ("scrap", 3, "metal_dust", 1), ("raw_copper", 1, "copper_wire", 8), ("old_tire", 1, "rubber", 2), ("bone", 1, "bone_meal", 6), ("gravel", 1, "sand", 1))      # what goes in, what comes out

def M(name, tip, hp, java, make=0, use=0, box=(1.02, 1.02), hook=1., turn=0, group="work", **k): return dict(name=name, tip=tip, hp=hp, floor=False, java=java, power=dict(make=make, use=use, box=box, hook=hook, turn=turn, group=group, **k))      # turn: 2 faces you, 4 faces away, 0 never turns. hook: how high cables hang on it
MACHINES = {
    "generator": M("Fuel Generator", "Makes 100 W. Loud. Use a Fuel Can on it, tap it to start", 80, "waxed_exposed_copper_grate", make=100, turn=2, hook=1.15),
    "solar":     M("Solar Panel", "Makes 20 W by day, under open sky", 30, "daylight_detector", make=20, box=(1.02, .42), hook=.38),
    "bank":      M("Battery Bank", "Stores power for the night", 80, "waxed_weathered_copper_grate", hook=1.1),
    "pole":      M("Power Pole", "Carries cables. Stack a few and zombies can't reach", 40, "waxed_lightning_rod", box=(.7, 1.02)),
    "switch":    M("Power Switch", "Tap it to cut or join the power", 60, "waxed_oxidized_copper_grate", turn=2),
    "lamp":      M("Lamp", "Bright light. Uses 5 W", 20, "waxed_copper_bulb", use=5, group="light"),
    "spotlight": M("Spotlight", "Slows zombies in front of it. Uses 15 W", 40, "waxed_copper_bulb", use=15, turn=4, group="guard"),
    "fence":     M("Electric Fence", "Shocks and stuns zombies. Pieces that touch share power. Uses 2 W", 80, "barrier", use=2, turn=2, group="guard"),
    "treadmill": M("Zombie Treadmill", "A zombie that steps on it runs for you. Makes 40 W", 80, "daylight_detector", make=40, box=(1.02, .42), hook=.95, turn=2),
    "fusebox":   M("Fuse Box", "Not enough power? It picks what stays on. Tap it to change the order", 60, "waxed_copper_grate", turn=2),
    "gate":      M("Electric Gate", "Opens for you and your car. Pieces that touch move together. Uses 1 W", 120, "barrier", use=1, turn=2, group="guard"),
    "alarm":     M("Alarm", "Rings when zombies hunt you, and 30 seconds before a horde. Uses 3 W", 40, "waxed_copper_grate", use=3, turn=2, hook=1.35, group="guard"),
    "power_bench": M("Powered Bench", "A Workbench close to it makes twice as much ammo. Uses 20 W", 80, "waxed_copper_grate", use=20, turn=2),
    "lift":      M("Garage Lift", "Repairs what is parked next to it. Put in Fuel Cans and it fills the tank too. Uses 15 W", 80, "daylight_detector", use=15, box=(1.02, .42), hook=.95, turn=2),
    "crusher":   M("Crusher", "Turns ore and junk into more. Uses 30 W", 100, "waxed_copper_grate", use=30, turn=2, hook=1.3),
    "charger":   M("Charging Station", "Charges the electric car or bike parked next to it. Uses 30 W", 80, "waxed_copper_grate", use=30, turn=2, hook=1.6, box=(1.02, 1.6)),
    "gas_pump": M("Gas Pump", "Give it power, then tap it with an Empty Can or park next to it. Uses 10 W", 200, "red_concrete", use=10, turn=2, hook=1.75, box=(1.02, 1.75)),
    "refinery":  M("Refinery", "Makes fuel and plastic from crude oil, or fuel from coal. Uses 40 W", 100, "waxed_copper_grate", use=40, turn=2, hook=1.7, box=(1.02, 1.7)),
    "chem":      M("Chemistry Station", "Makes special ammo, bombs, medicine and acid. Uses 25 W", 80, "waxed_copper_grate", use=25, turn=2, hook=1.35),
    "medstation": M("Medical Station", "Heals everybody within 4 blocks. Uses 15 W", 80, "waxed_copper_grate", use=15, turn=2, hook=1.5, box=(1.02, 1.5)),
    "tripwire":  M("Tripwire", "Lets power through when a zombie walks over it. Pieces that touch work as one", 20, "light[level=0]", box=(1.02, .3), hook=.2, turn=2),
    "motion":    M("Motion Sensor", "Lets power through when a zombie is within 12 blocks", 40, "waxed_lightning_rod", box=(.7, 1.02), hook=.95, turn=2),
    "vault_lock": M("Vault Lock", "Opens the vault next to it when it gets power. Uses 40 W", 200, "bedrock", use=40, turn=2, hook=1.05),
    "reactor":   M("Reactor", "Makes 500 W. A Fuel Rod lasts an hour. If it breaks while it runs, it leaks radiation", 200, "waxed_copper_grate", make=500, turn=2, hook=1.75, box=(1.02, 1.75)),
    "grid":      M("City Power Station", "Fix it, and the street lights and gas pumps around it work again. Makes 300 W", 200, "bedrock", make=300, turn=2, hook=1.95, box=(1.02, 1.95)),
    "radio":     M("Radio", "Tap it once a day. It may tell you where a locked bunker is. Uses 10 W", 60, "waxed_copper_grate", use=10, turn=2, hook=1.4),
    "camera":    M("Security Camera", "Looks where you look when you place it. See it on a Security Monitor. Uses 2 W", 30, "waxed_lightning_rod", use=2, box=(.7, .9), hook=.85, turn=4),
    "monitor":   M("Security Monitor", "Shows every camera on the same cables, up to 64 blocks away. Uses 5 W", 60, "waxed_copper_grate", use=5, turn=2),
    "oil_pump":  M("Oil Pump", "Rebuild it, give it power, then fill Empty Cans with crude oil. Loud. Uses 40 W", 200, "bedrock", use=40, turn=2, hook=1.6),
    "altar":     M("Soul Altar", "Trade Human Souls for a fight with a boss. The more you call, the harder they get", 200, "waxed_copper_grate", turn=2, hook=1.2),
    "conveyor":  M("Conveyor Belt", "Carries players, mobs and items the way you look when you place it. Tap to turn it, tap it with another one to go on. Hands power on to what touches it", 30, "petrified_oak_slab", box=(1.02, .53), hook=.55, turn=4),
    "elevator":  M("Elevator", "Stand in it to go up. Look down or sneak to go down. Tap it with another one to stack it, tap it to send items up or down", 40, "light[level=0]", hook=.9, turn=4),
    "sorter":    M("Sorter", "Use an item on one of its 4 sides and it goes out there. Tells 3 items apart. An empty hand picks the side for all the rest. Uses 10 W", 60, "waxed_copper_grate", use=10),
    "sorter_pro": M("Advanced Sorter", "Use an item on one of its 4 sides and it goes out there. Tells 9 items apart. An empty hand picks the side for all the rest. Uses 20 W", 60, "waxed_copper_grate", use=20),
    "unloader":  M("Chest Unloader", "Takes items out of a chest or barrel next to it and puts them on a belt, into a Sorter or another chest. Uses 10 W", 60, "waxed_copper_grate", use=10, turn=4),
    "keypad":    M("Keypad", "Opens a locked bunker for whoever knows the code", 200, "bedrock", turn=2),
}
TURRET = dict(use=20, hook=.95, group="guard")                    # a turret does nothing without power

# belts move: arrows that wander one way, in frames under each other
ANIM = {"belt_run": 16, "belt_up": 8, "belt_down": 8}
def frame(n, i):
    im = Image.new("RGBA", (16, 16)); p = im.load(); wide = ANIM[n]; c = (wide - 1) / 2
    for x in range(16):
        for y in range(16):
            v = 15 - y if n == "belt_down" else y; at = (v + 2 * i - int(abs(x % wide - c) * (1 if wide == 8 else .75))) % 8
            p[x, y] = (232, 196, 40, 255) if at < 2 and 0 < x % wide < wide - 1 else (58, 58, 64, 255) if at == 4 else (38, 38, 42, 255)
    return im
def strip(n, flip=False):
    im = Image.new("RGBA", (16, 64))
    for i in range(4): f = frame(n, i); im.paste(f.transpose(Image.Transpose.FLIP_TOP_BOTTOM) if flip else f, (0, 16 * i))
    return im

# ---------------------------------------------------------------- textures and shapes, in pixels: (from, to, texture). Front is low z
def textures():
    rnd = random.Random(9); out = {}
    def base(c, j=5):
        im = Image.new("RGBA", (16, 16)); p = im.load()
        for x in range(16):
            for y in range(16): p[x, y] = tuple(max(0, min(255, q + rnd.randint(-j, j))) for q in c) + (255,)
        return im, ImageDraw.Draw(im)
    R = lambda d, a, b, c, e, col: d.rectangle((a, b, c, e), fill=col + (255,))
    def edge(d, hi, lo): R(d, 0, 0, 15, 0, hi); R(d, 0, 0, 0, 15, hi); R(d, 0, 15, 15, 15, lo); R(d, 15, 0, 15, 15, lo)
    im, d = base((196, 142, 40)); edge(d, (236, 190, 88), (120, 82, 22))
    for y in (4, 6, 8, 10): R(d, 3, y, 12, y, (92, 62, 20))
    R(d, 2, 13, 13, 13, (150, 104, 30)); out["gen"] = im
    for n, c in (("dial", (60, 66, 60)), ("dial_on", (120, 230, 110))): im, d = base(c, 4); edge(d, (30, 32, 30), (20, 22, 20)); d.line((3, 4, 6, 1), fill=(230, 60, 50, 255)); out[n] = im
    im, d = base((26, 44, 92), 4)
    for q in (0, 5, 10, 15): R(d, q, 0, q, 15, (150, 164, 188)); R(d, 0, q, 15, q, (150, 164, 188))
    for x in (2, 7, 12):
        for y in (2, 7, 12): R(d, x, y, x, y, (84, 120, 190))
    out["panel"] = im
    for n, c in (("bank", (60, 64, 70)), ("bank_on", (110, 236, 120))):
        im, d = base((58, 76, 92)); edge(d, (112, 134, 152), (30, 40, 50))
        for x in (3, 7, 11): R(d, x, 4, x + 1, 11, c); R(d, x, 3, x + 1, 3, (24, 28, 34))
        out[n] = im
    im, d = base((112, 118, 124)); edge(d, (164, 172, 180), (62, 66, 72))
    for x, y in ((2, 2), (13, 2), (2, 13), (13, 13)): R(d, x, y, x, y, (200, 206, 212))
    out["box"] = im
    im, d = base((96, 88, 66), 4); edge(d, (70, 74, 80), (50, 54, 60)); R(d, 4, 4, 11, 11, (128, 118, 88)); out["lamp"] = im
    im, d = base((255, 236, 164), 4); edge(d, (120, 112, 92), (96, 90, 74)); R(d, 4, 4, 11, 11, (255, 250, 220)); out["lamp_on"] = im
    for n, c in (("white", (222, 224, 220)), ("copper", (198, 108, 66)), ("hazard", (232, 196, 40)), ("live", (150, 226, 255)), ("green", (90, 210, 90)), ("rubber", (30, 30, 34)), ("post", (104, 74, 46))): im, d = base(c); out[n] = im
    im, d = base((40, 40, 44), 4)
    for y in range(1, 16, 3): R(d, 0, y, 15, y, (66, 66, 72))
    out["belt"] = im
    for n in ANIM: out[n] = frame(n, 0)
    for n, c in (("fuses", (70, 72, 70)), ("fuses_on", (110, 236, 120))):
        im, d = base((128, 132, 128)); edge(d, (176, 182, 176), (78, 82, 78)); R(d, 2, 2, 13, 13, (52, 54, 56))
        for y in (3, 6, 9): R(d, 4, y, 9, y + 1, (30, 30, 32)); R(d, 8, y, 9, y + 1, (212, 200, 170)); R(d, 11, y, 12, y + 1, c)
        out[n] = im
    im, d = base((96, 104, 112)); edge(d, (150, 160, 168), (56, 62, 68)); R(d, 0, 7, 15, 8, (72, 80, 88)); out["gate"] = im
    for n, c in (("siren", (122, 34, 30)), ("siren_on", (255, 84, 64))): im, d = base(c, 4); R(d, 0, 12, 15, 15, (60, 62, 66)); out[n] = im
    im, d = base((116, 82, 50)); edge(d, (150, 110, 70), (74, 50, 30)); R(d, 1, 2, 14, 7, (70, 76, 84)); R(d, 2, 3, 6, 6, (150, 160, 170)); R(d, 9, 3, 13, 6, (196, 142, 40)); R(d, 1, 10, 14, 10, (84, 58, 34)); out["tools"] = im
    im, d = base((134, 140, 146))
    for x in range(0, 16, 4):
        for y in range(0, 16, 4): R(d, x + (y // 4 % 2) * 2, y, min(15, x + (y // 4 % 2) * 2 + 1), y, (184, 190, 196))
    out["plate"] = im
    im, d = base((150, 78, 40)); edge(d, (206, 122, 72), (92, 44, 20)); R(d, 2, 4, 13, 10, (28, 28, 30))
    for x in range(2, 14, 4): d.polygon([(x, 4), (x + 3, 4), (x + 1, 7)], fill=(180, 186, 192, 255)); d.polygon([(x, 10), (x + 3, 10), (x + 2, 8)], fill=(180, 186, 192, 255))
    out["jaws"] = im
    for n, c in (("charge", (54, 60, 68)), ("charge_on", (64, 206, 214))):
        im, d = base((214, 218, 218), 4); edge(d, (244, 246, 246), (150, 156, 158)); R(d, 3, 2, 12, 12, (34, 38, 44)); d.polygon([(9, 3), (5, 8), (7, 8), (6, 11), (10, 6), (8, 6)], fill=c + (255,)); out[n] = im
    for n, c in (("gas_pump", (52, 58, 52)), ("gas_pump_on", (150, 236, 130))):
        im, d = base((172, 44, 38)); edge(d, (214, 86, 74), (104, 24, 22)); R(d, 3, 2, 12, 7, (30, 32, 34)); R(d, 4, 3, 11, 4, c); R(d, 4, 6, 8, 6, c); R(d, 3, 10, 12, 13, (206, 200, 186)); out[n] = im
    for n, c in (("lock", (150, 40, 34)), ("lock_on", (90, 230, 100))):
        im, d = base((74, 80, 88)); edge(d, (126, 134, 142), (40, 44, 50)); d.ellipse((3, 3, 12, 12), fill=(150, 158, 166, 255)); d.ellipse((5, 5, 10, 10), fill=(52, 56, 62, 255)); d.line((8, 3, 8, 12), fill=(196, 202, 208, 255)); d.line((3, 8, 12, 8), fill=(196, 202, 208, 255)); R(d, 7, 7, 8, 8, c); out[n] = im
    for n, c in (("core", (52, 74, 48)), ("core_on", (150, 255, 90))):
        im, d = base((60, 66, 70)); edge(d, (110, 118, 124), (34, 38, 42)); R(d, 3, 2, 12, 13, (26, 32, 28))
        for x in (4, 7, 10): R(d, x, 3, x + 1, 12, c)
        out[n] = im
    im, d = base((236, 200, 36)); d.ellipse((2, 2, 13, 13), fill=(30, 30, 30, 255)); d.pieslice((3, 3, 12, 12), 60, 120, fill=(236, 200, 36, 255)); d.pieslice((3, 3, 12, 12), 180, 240, fill=(236, 200, 36, 255)); d.pieslice((3, 3, 12, 12), 300, 360, fill=(236, 200, 36, 255)); out["trefoil"] = im
    for n, c in (("tuner", (70, 60, 40)), ("tuner_on", (255, 190, 80))):
        im, d = base((92, 78, 52)); edge(d, (140, 120, 84), (56, 46, 30)); R(d, 2, 2, 13, 6, c); d.line((8, 2, 8, 6), fill=(210, 40, 30, 255))
        for y in (9, 11, 13): R(d, 2, y, 8, y, (44, 38, 28))
        d.ellipse((10, 9, 13, 12), fill=(196, 190, 176, 255)); out[n] = im
    for n, c, g in (("screen", (26, 30, 34), (40, 46, 50)), ("screen_on", (44, 88, 70), (110, 236, 150))):
        im, d = base((40, 44, 50)); edge(d, (92, 98, 106), (24, 26, 30)); R(d, 2, 2, 13, 13, c); d.line((7, 2, 7, 13), fill=(30, 34, 38, 255)); d.line((2, 7, 13, 7), fill=(30, 34, 38, 255))
        for x, y in ((3, 3), (9, 4), (4, 10), (10, 9)): R(d, x, y, x + 1, y + 2, g)
        out[n] = im
    for n, c in (("keys", (170, 52, 40)), ("keys_on", (90, 230, 100))):
        im, d = base((62, 68, 76)); edge(d, (112, 120, 128), (34, 38, 44)); R(d, 3, 2, 12, 4, c)
        for x in (4, 7, 10):
            for y in (6, 9, 12): R(d, x, y, x + 1, y + 1, (206, 210, 206))
        out[n] = im
    for n, c in (("meter", (96, 34, 30)), ("meter_on", (110, 236, 120))):
        im, d = base((120, 128, 130)); edge(d, (176, 184, 186), (70, 76, 78)); R(d, 3, 3, 12, 8, (28, 32, 34)); R(d, 4, 4, 5, 7, c); R(d, 7, 5, 8, 7, c); R(d, 10, 4, 11, 7, c); R(d, 3, 11, 12, 12, (232, 196, 40)); out[n] = im
    for n, c in (("gauge", (44, 48, 54)), ("gauge_on", (240, 170, 60))):
        im, d = base((150, 154, 150)); edge(d, (200, 204, 200), (92, 96, 94)); d.ellipse((3, 3, 12, 12), fill=(24, 26, 30, 255)); d.ellipse((5, 5, 10, 10), fill=c + (255,)); d.line((8, 8, 11, 4), fill=(230, 60, 50, 255)); out[n] = im
    for n, c in (("brew", (72, 88, 80)), ("brew_on", (150, 236, 90))):
        im, d = base((190, 214, 210), 4); edge(d, (230, 246, 242), (120, 140, 138)); R(d, 2, 6, 13, 14, c); R(d, 2, 6, 13, 6, tuple(min(255, q + 40) for q in c)); out[n] = im
    for n, c in (("cross", (150, 60, 56)), ("cross_on", (240, 60, 52))):
        im, d = base((226, 228, 224), 4); edge(d, (250, 250, 246), (164, 168, 164)); R(d, 6, 3, 9, 12, c); R(d, 3, 6, 12, 9, c); out[n] = im
    im, d = base((94, 116, 88)); edge(d, (138, 162, 130), (54, 70, 50))
    for y in (4, 11): R(d, 0, y, 15, y, (64, 82, 60))
    out["vat"] = im
    return out
FULL = ((0, 0, 0), (16, 16, 16))
def machine(k, on):
    if k == "generator": return [(*FULL, "gen"), ((3, 16, 4), (12, 18.5, 11), "red"), ((12, 16, 12), (14, 20, 14), "dark"), ((4, 5, -.6), (10, 11, 0), "dial_on" if on else "dial")]
    if k == "solar": return [((0, 0, 0), (16, 4, 16), "box"), ((-.1, 4, -.1), (16.1, 6.1, 16.1), "panel")]
    if k == "bank": return [(*FULL, "bank_on" if on else "bank"), ((3, 16, 6), (6, 18, 10), "copper"), ((10, 16, 6), (13, 18, 10), "red")]
    if k == "pole": return [((5.8, 0, 5.8), (10.2, 16, 10.2), "post"), ((2, 11, 7), (14, 13, 9), "post"), ((2, 13, 7), (4, 16, 9), "white"), ((12, 13, 7), (14, 16, 9), "white")]
    if k == "switch": return [(*FULL, "box"), ((5, 3, -.5), (11, 13, 0), "dark"), ((7, 8, -2.5), (9, 12, -.5), "green") if on else ((7, 4, -2.5), (9, 8, -.5), "red")]
    if k == "lamp": return [(*FULL, "lamp_on" if on else "lamp")]
    if k == "spotlight": return [(*FULL, "box"), ((2, 2, -1), (14, 14, 0), "dark"), ((3, 3, -1.4), (13, 13, -1), "lamp_on" if on else "lamp")]
    if k == "fence": return [((x, 0, 6), (x + 3, 16, 10), "hazard") for x in (0, 13)] + [((3, y, 7.4), (13, y + 1.2, 8.6), "live" if on else "shiny") for y in (3, 8, 13)]
    if k == "treadmill": return [((-.1, 0, -.1), (16.1, 5, 16.1), "box"), ((2, 5, -.1), (14, 6.2, 16.1), "belt"), ((0, 5, 0), (2, 6.8, 16), "hazard"), ((14, 5, 0), (16, 6.8, 16), "hazard"), ((0, 6.8, 0), (1.5, 15, 1.5), "dark"), ((14.5, 6.8, 0), (16, 15, 1.5), "dark"), ((0, 15, 0), (16, 18, 1.5), "dial_on" if on else "dial")]
    if k == "fusebox": return [(*FULL, "box"), ((2, 1, -1), (14, 15, 0), "fuses_on" if on else "fuses")]
    if k == "gate": return [((0, 0, 6.4), (16, .8, 9.6), "hazard")] if on else [((0, 0, 6.4), (16, 2, 9.6), "gate"), ((0, 14, 6.4), (16, 16, 9.6), "gate"), ((0, 7, 6.2), (16, 9, 9.8), "hazard")] + [((x, 2, 7), (x + 2, 14, 9), "gate") for x in (1, 5, 9, 13)]
    if k == "alarm": return [(*FULL, "box"), ((5, 16, 5), (11, 21, 11), "siren_on" if on else "siren"), ((4, 4, -1.5), (12, 12, 0), "dark"), ((6, 6, -2.5), (10, 10, -1.5), "red")]
    if k == "power_bench": return [(*FULL, "tools"), ((-.2, 14.5, -.2), (16.2, 16.2, 16.2), "plate"), ((2, 16.2, 9), (7, 19, 14), "gen"), ((9, 16.2, 3), (14, 17, 8), "shiny"), ((0, 16.2, 15), (16, 24, 16), "box"), ((2, 20.5, 14.4), (14, 22.5, 15), "lamp_on" if on else "lamp")]
    if k == "lift": return [((-.1, 0, -.1), (16.1, 5, 16.1), "box"), ((0, 5, 0), (16, 6.2, 16), "plate"), ((1, 6.2, 0), (4, 7.4, 16), "hazard"), ((12, 6.2, 0), (15, 7.4, 16), "hazard"), ((6, 6.2, 12), (10, 15, 16), "red"), ((7, 11, 11.5), (9, 13, 12), "dial_on" if on else "dial")]
    if k == "crusher": return [(*FULL, "jaws"), ((0, 16, 0), (16, 20, 2), "box"), ((0, 16, 14), (16, 20, 16), "box"), ((0, 16, 2), (2, 20, 14), "box"), ((14, 16, 2), (16, 20, 14), "box"), ((12.5, 12, -.6), (14.5, 14, 0), "green" if on else "red")]
    if k == "charger": return [((0, 0, 0), (16, 2, 16), "dark"), ((2, 2, 4), (14, 24, 13), "white"), ((3, 11, 3.4), (13, 22, 4), "charge_on" if on else "charge"), ((2, 24, 4), (14, 25, 13), "live" if on else "dark"), ((14, 12, 7), (16, 17, 10), "dark"), ((14.6, 3, 8), (15.6, 12, 9), "rubber"), ((2, 3, 3.6), (14, 5, 4), "hazard")]
    if k == "gas_pump": return [((-.1, 0, -.1), (16.1, 2, 16.1), "box"), ((1, 2, 2), (15, 26, 14), "red"), ((2, 14, 1.4), (14, 25, 2), "gas_pump_on" if on else "gas_pump"), ((.5, 26, 1.5), (15.5, 28, 14.5), "white"), ((15, 13, 6), (17, 19, 10), "dark"), ((15.6, 3, 7.5), (16.6, 13, 8.5), "rubber"), ((2, 4, 1.6), (14, 11, 2), "white")]
    if k == "refinery": return [((0, 0, 0), (16, 3, 16), "dark"), ((1, 3, 3), (9, 22, 13), "vat"), ((10, 3, 5), (15, 26, 11), "gate"), ((9, 17, 7), (10, 19, 9), "copper"), ((3, 22, 6), (7, 24, 10), "dark"), ((11, 26, 6.5), (14, 28, 9.5), "live" if on else "dark"), ((2, 9, 2.2), (8, 15, 3), "gauge_on" if on else "gauge"), ((1, 3.2, 1.6), (15, 5, 2.4), "hazard")]
    if k == "chem": return [((0, 0, 0), (16, 13, 16), "gate"), ((-.2, 13, -.2), (16.2, 14.6, 16.2), "plate"), ((2, 14.6, 8), (7, 21, 13), "brew_on" if on else "brew"), ((3.6, 21, 9.6), (5.4, 23.6, 11.4), "white"), ((9.4, 14.6, 9), (12, 19, 11.6), "brew_on" if on else "brew"), ((12.8, 14.6, 4), (14.8, 18, 6), "brew"), ((2, 14.6, 2), (8, 15.6, 6), "dark"), ((3, 3, -.6), (13, 10, 0), "dial_on" if on else "dial")]
    if k == "medstation": return [((1, 0, 3), (15, 3, 13), "dark"), ((2, 3, 4), (14, 24, 12), "white"), ((3, 11, 3.2), (13, 21, 4), "cross_on" if on else "cross"), ((3, 5, 3.4), (13, 8, 4), "dial_on" if on else "dial"), ((14, 14, 6), (15.6, 20, 10), "dark"), ((2, 24, 5), (14, 25, 11), "live" if on else "dark")]
    if k == "tripwire": return [((x, 0, 7), (x + 2, 4, 9), "hazard") for x in (0, 14)] + [((2, 2.4, 7.7), (14, 3, 8.3), "siren_on" if on else "rubber")]
    if k == "motion": return [((4, 0, 4), (12, 1.5, 12), "dark"), ((7, 1.5, 7), (9, 8, 9), "gate"), ((3.5, 8, 5), (12.5, 15, 11), "box"), ((5, 9.5, 4), (11, 13.5, 5), "siren_on" if on else "green")]
    if k == "vault_lock": return [(*FULL, "box"), ((1, 1, -2), (15, 15, 0), "lock_on" if on else "lock"), ((7, 3, -3), (9, 13, -2), "shiny"), ((3, 7, -3), (13, 9, -2), "shiny")]
    if k == "reactor": return [((-.1, 0, -.1), (16.1, 3, 16.1), "box"), ((1, 3, 1), (15, 23, 15), "core_on" if on else "core"), ((0, 23, 0), (16, 26, 16), "box"), ((4, 26, 4), (12, 28, 12), "live" if on else "dark"), ((5, 8, .4), (11, 14, 1), "trefoil"), ((0, 11, 0), (16, 13, 1), "hazard"), ((0, 3, 0), (2, 23, 2), "gate"), ((14, 3, 0), (16, 23, 2), "gate"), ((0, 3, 14), (2, 23, 16), "gate"), ((14, 3, 14), (16, 23, 16), "gate")]
    if k == "grid": return [((-.1, 0, -.1), (16.1, 2, 16.1), "dark"), ((0, 2, 3), (16, 28, 16), "gate"), ((2, 14, 2), (14, 26, 3), "meter_on" if on else "meter"), ((3, 5, 2), (13, 11, 3), "fuses_on" if on else "fuses"), ((2, 28, 7), (5, 31, 10), "copper"), ((11, 28, 7), (14, 31, 10), "copper"), ((0, 12, 2.4), (16, 13.4, 3), "hazard")]
    if k == "radio": return [((0, 0, 1), (16, 12, 15), "tuner_on" if on else "tuner"), ((-.1, 12, .9), (16.1, 13, 15.1), "dark"), ((13, 13, 12), (14, 26, 13), "shiny"), ((3, 13, 5), (11, 15, 7), "dark")]
    if k == "camera": return [((5, 0, 5), (11, 1.5, 11), "dark"), ((7, 1.5, 7), (9, 8, 9), "gate"), ((5, 8, 3), (11, 13, 13), "white"), ((6, 9, 1.6), (10, 12, 3), "dark"), ((7, 9.7, 1.2), (9, 11.3, 1.6), "panel"), ((9.4, 13, 10), (10.6, 14, 11.2), "live" if on else "red")]
    if k == "monitor": return [(*FULL, "box"), ((.6, 2, -.6), (15.4, 14.6, 0), "screen_on" if on else "screen"), ((3, 16, 6), (13, 17, 10), "dark")]
    if k == "conveyor": return [((0, 0, 0), (16, 6.6, 16), "gate"), ((1.5, 6.6, 0), (14.5, 8.05, 16), "belt_run"), ((-.05, 0, 0), (1.5, 8.6, 16), "hazard"), ((14.5, 0, 0), (16.05, 8.6, 16), "hazard")]
    if k == "elevator": return [((x, 0, z), (x + 1.6, 16, z + 1.6), "hazard") for x in (0, 14.4) for z in (0, 14.4)] + [((x, 0, 4), (x + .8, 16, 12), "belt_down" if on else "belt_up") for x in (0, 15.2)] + [((x, 0, 1.6), (x + 1, 1, 14.4), "gate") for x in (0, 15)] + [((1.6, 15.2, 0), (14.4, 16, .8), "live")]
    if k == "oil_pump": return [(*FULL, "vat"), ((1, 2, -1), (15, 5, 0), "hazard"), ((4, 7, -.8), (12, 14, 0), "gauge_on" if on else "gauge"), ((12, 16, 2), (14.4, 25, 4.4), "dark"), ((-.8, 3, 4), (0, 13, 12), "plate"), ((16, 3, 4), (16.8, 13, 12), "plate")]
    if k == "altar": return [((0, 0, 0), (16, 3, 16), "box"), ((2, 3, 2), (14, 11, 14), "dark"), ((1, 11, 1), (15, 14, 15), "box"), ((4, 14, 4), (12, 14.4, 12), "live")] + [((x, 14, z), (x + 2, 18, z + 2), "white") for x in (1, 13) for z in (1, 13)] + [((x + .5, 18, z + .5), (x + 1.5, 19.5, z + 1.5), "live") for x in (1, 13) for z in (1, 13)] + [((5, 5, 1.6), (11, 10, 2), "white"), ((6, 7, 1.4), (7.5, 8.5, 1.6), "live"), ((8.5, 7, 1.4), (10, 8.5, 1.6), "live")]
    if k in SORTS: return [((.8, 0, .8), (15.2, 16, 15.2), "box" if k == "sorter" else "gate")] + [((x, 0, z), (x + 2, 16.1, z + 2), "hazard" if k == "sorter" else "copper") for x in (-.05, 14.05) for z in (-.05, 14.05)] + [((4, 16, 4), (12, 17, 12), "dark"), ((6, 17, 6), (10, 18, 10), "green" if on else "red")]
    if k == "unloader": return [(*FULL, "vat"), ((2, 2, -.6), (14, 14, 0), "hazard"), ((4, 4, -.8), (12, 12, -.6), "dark"), ((3, 3, 16), (13, 13, 17), "copper"), ((5, 16, 5), (11, 17, 11), "dark"), ((7, 17, 7), (9, 18, 9), "green" if on else "red")]
    if k == "keypad": return [(*FULL, "box"), ((3, 2, -1), (13, 14, 0), "keys_on" if on else "keys")]
def port(side, state):
    """One side of a sorter, south, west, north or east: 0 shut (things come in there), 1 a way out for what was picked, 2 the way for all the rest."""
    boxes = [((2.5, 2.5, 0), (13.5, 13.5, .8), "plate")] if state == 0 else [((2, 2, -.3), (14, 14, .8), "hazard" if state == 1 else "live"), ((3, 3, -.5), (13, 13, -.3), "rubber")]
    def turn(x, z): return {2: (x, z), 0: (16 - x, 16 - z), 3: (16 - z, x), 1: (z, 16 - x)}[side]
    out = []
    for a, b, t in boxes: p, q = turn(a[0], a[2]), turn(b[0], b[2]); out.append(((min(p[0], q[0]), a[1], min(p[1], q[1])), (max(p[0], q[0]), b[1], max(p[1], q[1])), t))
    return out
SHAPES = {k: machine(k, False) for k in MACHINES}
# The moving part of the oil pump, in pixels around the point it rocks on: UP blocks above the floor of the machine and AWAY blocks behind it. The well is at low z
JACK = dict(away=3, up=3.25, tilt=14, time=80, head=-48, tail=47.7)      # degrees it tips either way, and ticks for up and down again
JACKS = {
    "beam": [((-2, -2, -44), (2, 3, 50), "hazard"), ((-4.5, -4, -3.5), (4.5, 1, 3.5), "dark"), ((-3, -6, -49), (3, 7, -44), "red"), ((-3, -12, -47.6), (3, -6, -43), "red"), ((-3, 7, -47.6), (3, 12, -43), "red"), ((-7, -8, 22), (7, 6, 36), "gate"), ((-5.5, -1, 46.5), (5.5, 1.4, 49), "dark")],
    "frame": [((x, -52, z), (x + 3, -4, z + 3), "box") for x in (-8, 5) for z in (-5, 2)] + [((-8, y, -5.6), (8, y + 2.4, -4.4), "dark") for y in (-44, -30, -16)] + [((-8, y, 4.4), (8, y + 2.4, 5.6), "dark") for y in (-44, -30, -16)] + [((-8.4, -6, -5.4), (8.4, -3, 5.4), "gate")],      # stands still
    "rod": [((-.8, -49, -50.6), (.8, 1, -49), "shiny"), ((-2, -26, -51), (2, -23, -48.6), "dark")],
    "arm": [((-5.4, -48, 46.6), (-3.6, 0, 48.8), "dark"), ((3.6, -48, 46.6), (5.4, 0, 48.8), "dark")]}
# An oil rig from its middle, blocks east and south: its barrels, one of its tanks and the machine of the pump. Rigs from before 0.12 get their pump this way
RIG = dict(barrels=((1, -2), (-2, 0), (5, -1)), tank=(8, -4), pump=(11, 8), lamp=16)
def turned(r, x, z):
    for _ in range(r): x, z = -z, x
    return x, z
def old_rigs():
    """Where a rig and its pump are, seen from any of its barrels: (middle, tank, machine, step towards the well)."""
    out = []
    for r in range(4):
        t, p, way = turned(r, *RIG["tank"]), turned(r, *RIG["pump"]), turned(r, -1, 0)
        for b in RIG["barrels"]: x, z = turned(r, *b); out.append(((-x, -z), (t[0] - x, t[1] - z), (p[0] - x, p[1] - z), way))
    return out
CABLE = [((7.4, 7.4, 0), (8.6, 8.6, 16), "rubber")]        # one block of cable, stretched to length
PARTS = 4                                                  # straight pieces a hanging cable is made of
SAG = .05                                                  # how far the middle hangs down, for every block sideways
DROP = (.375, .875, .875, .375)                            # how much of that the middle of each piece hangs, and how steep it is
SLOPE = (-.75, -.25, .25, .75)
def lit(k): return [b for b in machine(k, True)] != SHAPES[k]
NUKE = ("reactor", "grid", "radio", "vault_lock", "keypad", "altar")
KIT_NUKE = {**{k: 2 for k in NUKE}, "uranium_rod": 4, "transformer": 4, "motor": 2, "copper_wire": 32, "uranium": 4, "raw_titanium": 16, "titanium": 16, "hazard_helmet": 1, "hazard_chestplate": 1, "hazard_leggings": 1, "hazard_boots": 1, "cable": 16, "lamp": 8}
KIT = {**{k: 4 for k in MACHINES if k not in (*NUKE, "camera", "monitor")}, "pole": 16, "fence": 16, "lamp": 8, "cable": 32, "fuel_can": 4, "gate": 16, "tripwire": 16, "conveyor": 32, "elevator": 32, "repair_kit": 4, "raw_iron": 32, "ammo_rifle": 64, "turret": 2, "ammo_pistol": 64, "oil_pump": 1, "coal": 16, "empty_can": 4}
