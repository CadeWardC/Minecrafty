"""Electricity, shared by both editions: machines, numbers and shapes. Power is in watts, a battery bank holds watt-seconds.
A cable joins two machines (up to REACH blocks). Fences touching each other carry power too. Everything joined together is one network."""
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
BOOST = dict(damage=6, range=24)                  # a turret on power, which also shoots twice as fast

def M(name, tip, hp, java, make=0, use=0, box=(1.02, 1.02), hook=1., turn=0, **k): return dict(name=name, tip=tip, hp=hp, floor=False, java=java, power=dict(make=make, use=use, box=box, hook=hook, turn=turn, **k))      # turn: 2 faces you, 4 faces away, 0 never turns. hook: how high cables hang on it
MACHINES = {
    "generator": M("Fuel Generator", "Makes 100 W. Loud. Use a Fuel Can on it, tap it to start", 80, "waxed_exposed_copper_grate", make=100, turn=2, hook=1.15),
    "solar":     M("Solar Panel", "Makes 20 W by day, under open sky", 30, "daylight_detector", make=20, box=(1.02, .42), hook=.38),
    "bank":      M("Battery Bank", "Stores power for the night", 80, "waxed_weathered_copper_grate", hook=1.1),
    "pole":      M("Power Pole", "Carries cables. Stack a few and zombies can't reach", 40, "waxed_lightning_rod", box=(.7, 1.02)),
    "switch":    M("Power Switch", "Tap it to cut or join the power", 60, "waxed_oxidized_copper_grate", turn=2),
    "lamp":      M("Lamp", "Bright light. Uses 5 W", 20, "waxed_copper_bulb", use=5),
    "spotlight": M("Spotlight", "Slows zombies in front of it. Uses 15 W", 40, "waxed_copper_bulb", use=15, turn=4),
    "fence":     M("Electric Fence", "Shocks and stuns zombies. Pieces that touch share power. Uses 2 W", 80, "barrier", use=2, turn=2),
}
TURRET = dict(use=20, hook=.95)                    # a turret takes power too once it has a cable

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
SHAPES = {k: machine(k, False) for k in MACHINES}
CABLE = [((7.4, 7.4, 0), (8.6, 8.6, 16), "rubber")]        # one block of cable, stretched to length
PARTS = 4                                                  # straight pieces a hanging cable is made of
SAG = .05                                                  # how far the middle hangs down, for every block sideways
DROP = (.375, .875, .875, .375)                            # how much of that the middle of each piece hangs, and how steep it is
SLOPE = (-.75, -.25, .25, .75)
def lit(k): return [b for b in machine(k, True)] != SHAPES[k]
KIT = {**{k: 4 for k in MACHINES}, "pole": 16, "fence": 16, "lamp": 8, "cable": 32, "fuel_can": 4, "repair_kit": 4, "turret": 2, "ammo_pistol": 64}
