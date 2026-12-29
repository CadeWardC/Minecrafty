"""Survivors, safe zones, traders, air drops and the hunter helicopter, shared by both editions: numbers, prices, skins."""
import math, random
from PIL import Image
import cars as C, foes as F, power as E, undead as U

# ---- raiders: armed survivors who guard air drops. damage in half hearts per hit, hit = chance in % (Java) ----
RAIDER = dict(name="Raider", hp=24, speed=.27, damage=3, range=20, wait=(24, 44), hit=50, loot=[("ammo_rifle", 60, 4, 12), ("ammo_pistol", 40, 4, 12), ("scrap", 60, 1, 3), ("bandage", 25, 1, 1), ("rifle", 3, 1, 1)])
# a raider with a helmet, a thick vest and a bigger gun, who guards the crashed aircraft
HEAVY = dict(name="Heavy Raider", hp=60, speed=.23, damage=5, range=24, wait=(16, 28), hit=55, loot=[("ammo_rifle", 80, 10, 24), ("steel", 60, 2, 5), ("medkit", 30, 1, 1), ("ammo_ap", 25, 8, 16), ("lmg", 5, 1, 1)])
# ---- survivors: now and then one holds out in a building of a city. They shoot what comes close, and give something to whoever talks to them first ----
# chance = in % for a building in a city, looks = how many skins there are, hit = chance to hit in % (Java), near = they do nothing while nobody is this close
SURVIVOR = dict(name="Survivor", hp=40, speed=.25, damage=4, range=16, wait=(20, 34), hit=70, looks=3, chance=12, near=48,
    first=["You're alive! Here, take this. I have enough.", "Don't shoot! I'm not one of them. Take this and be careful.", "I haven't seen anybody in weeks. This is for you.", "You look like you need this more than I do."],
    lines=["Stay quiet. They hear everything.", "I'm staying here. The roof is good and the stairs are narrow.", "At night they run. Don't be outside then.", "There are traders in the safe zone. They want scrap.", "If you see smoke, something crashed. You won't be alone there.",
        "The ones with shields only care about bullets from the front.", "Never stand close to the fat ones when they hiss.", "Barbed wire holds. Nothing they do breaks it.", "I had a car once. No fuel, no car.", "Somebody screams in the subway every night."])
# ---- supply drops: seconds between two, how far from a player, how long it stays ----
DROP = dict(low=1500, high=2700, near=90, far=160, stay=1200, close=40, seen=56, height=30)
# four kinds. weight = how often, guards = who waits there for one player, more = for every other player close by, most = all of them together at most
# off, pitch, roll, sink = where the wreck lies: blocks from the barrel, degrees, blocks into the ground
DROPS = {
    "crate": dict(name="Air Drop", the="air drop", danger="Low", color="green", weight=40, loot="airdrop", xp=100, guards=dict(raider=5), more=("raider", 2), most=10, text="Supplies are coming down", who="Raiders are after them too"),
    "heli": dict(name="Crashed Helicopter", the="crashed helicopter", danger="Medium", color="yellow", weight=28, loot="crash_heli", xp=140, guards=dict(raider=6, heavy=1), more=("raider", 2), most=12, text="A helicopter went down", who="Raiders are already there", wreck="heli", off=5, pitch=11, roll=15, sink=.2),
    "cargo": dict(name="Crashed Cargo Plane", the="crashed cargo plane", danger="High", color="gold", weight=20, loot="crash_cargo", xp=180, guards=dict(walker=5, runner=4, riot=2, spitter=2, tank=1), more=("runner", 3), most=22, text="A cargo plane went down", who="What it was carrying got out", wreck="cargo", off=7, pitch=7, roll=-9, sink=.3),
    "gunship": dict(name="Downed Gunship", the="downed gunship", danger="Extreme", color="red", weight=12, loot="crash_gunship", xp=250, guards=dict(raider=8, heavy=3), more=("heavy", 1), most=16, text="A gunship was shot down", who="A whole gang of raiders is guarding it", wreck="chopper", off=6, pitch=-7, roll=17, sink=.3)}
def ring(i): a = i * 2.4; r = 4 + (i * 1.7) % 4; return round(math.cos(a) * r, 1), round(math.sin(a) * r, 1)       # where guard number i stands, in blocks from the barrel
# ---- the hunter: only comes for somebody who has been alive this many ticks. A burst is `shots` shots, `gap` ticks apart, then `rest` ticks of quiet ----
HUNTER = dict(name="Hunter Helicopter", low=1800, high=3600, lived=24000, hp=240, damage=3, hit=45, radius=18, height=13, speed=450, range=44, shots=6, gap=4, rest=60, bored=1200, stay=4800, blast=8, xp=150)
# ---- safe zones: how far the peace reaches from the middle, sideways and up or down ----
SAFE = dict(radius=24, height=24)

# what is in a landed crate, and what a shot down helicopter leaves behind: like the containers in world.py
M = "minecraft:"
LOOT = {
    "airdrop": [("rifle", 10, 1, 1), ("hunting", 8, 1, 1), ("lmg", 6, 1, 1), ("auto_shotgun", 8, 1, 1), ("sniper", 6, 1, 1), ("scope", 8, 1, 1), ("ammo_rifle", 30, 24, 48), ("ammo_shell", 14, 12, 24), ("ammo_magnum", 12, 12, 24), ("medkit", 16, 1, 2), ("launcher", 5, 1, 1), ("grenade", 10, 3, 6), ("ammo_ap", 10, 16, 32), ("turret", 8, 1, 2), ("steel", 18, 8, 20), ("fuel_can", 14, 1, 3), ("repair_kit", 14, 1, 3), ("barricade_steel", 10, 4, 10), ("mine", 10, 2, 5), (M+"golden_apple", 8, 1, 2), (M+"diamond", 6, 1, 3)],
    "crash_heli": [("rotor", 14, 1, 1), ("engine", 12, 1, 1), ("battery", 12, 1, 2), ("rifle", 10, 1, 1), ("hunting", 8, 1, 1), ("lmg", 8, 1, 1), ("auto_shotgun", 8, 1, 1), ("sniper", 8, 1, 1), ("sniper12", 4, 1, 1), ("ammo_rifle", 30, 32, 64), ("ammo_ap", 14, 16, 32), ("medkit", 18, 1, 3), ("grenade", 12, 3, 6), ("steel", 20, 10, 24), ("fuel_can", 18, 2, 4), ("circuit", 10, 1, 3), ("repair_kit", 14, 1, 3)],
    "crash_cargo": [("steel", 26, 24, 48), ("scrap", 26, 24, 48), ("circuit", 18, 2, 5), ("copper_wire", 18, 12, 24), ("rubber", 14, 6, 14), ("battery", 14, 1, 3), ("engine", 14, 1, 2), ("medkit", 20, 2, 4), ("bandage", 14, 6, 12), ("turret", 12, 1, 2), ("barricade_steel", 16, 12, 24), ("wire", 14, 8, 16), ("mine", 12, 3, 6), ("ammo_rifle", 26, 32, 64), ("ammo_shell", 18, 16, 32), ("fuel_can", 18, 2, 5), ("raw_titanium", 10, 2, 6), ("lmg", 8, 1, 1), ("sniper", 8, 1, 1), (M+"golden_apple", 14, 1, 3), (M+"diamond", 10, 2, 4)],
    "crash_gunship": [("minigun", 12, 1, 1), ("rocket", 9, 1, 1), ("railgun", 5, 1, 1), ("sniper12", 10, 1, 1), ("lmg", 12, 1, 1), ("auto_shotgun", 10, 1, 1), ("launcher", 12, 1, 1), ("ammo_rocket", 12, 2, 5), ("ammo_rifle", 30, 48, 64), ("ammo_ap", 20, 24, 48), ("grenade", 16, 4, 8), ("medkit", 20, 2, 4), ("adrenaline", 12, 1, 3), ("rotor", 12, 1, 2), ("engine", 12, 1, 2), ("steel", 18, 16, 32), ("titanium", 12, 2, 6), (M+"golden_apple", 12, 1, 3), (M+"diamond", 12, 2, 5)],
    "survivor": [("ammo_pistol", 24, 12, 24), ("ammo_rifle", 20, 10, 20), ("ammo_shell", 14, 6, 12), ("bandage", 24, 2, 4), ("medkit", 8, 1, 1), ("painkillers", 10, 1, 1), ("scrap", 14, 4, 8), (M+"bread", 20, 2, 5), (M+"cooked_beef", 14, 2, 3)],
    "hunter": [("minigun", 8, 1, 1), ("sniper12", 8, 1, 1), ("rotor", 20, 1, 1), ("engine", 20, 1, 2), ("battery", 14, 1, 1), ("chassis", 10, 1, 1), ("steel", 24, 6, 14), ("scrap", 24, 8, 16), ("ammo_rifle", 24, 20, 40), ("fuel_can", 14, 1, 2), ("lmg", 5, 1, 1)]}
ROLLS = dict(airdrop=(8, 11), crash_heli=(9, 12), crash_cargo=(12, 16), crash_gunship=(11, 14), hunter=(5, 7), survivor=(2, 2)); LOOT |= F.LOOT; ROLLS |= F.ROLLS

# ---- traders: what they sell, as (item, how many, price in Scrap Metal). Scrap is the money ----
TRADERS = {
    "guns": dict(name="Gun Dealer", hello="Guns, ammo, no questions.", sells=[("ammo_pistol", 24, 12), ("ammo_magnum", 12, 14), ("ammo_shell", 8, 10), ("ammo_rifle", 20, 18), ("pistol", 1, 60), ("magnum", 1, 75), ("pump", 1, 90), ("smg", 1, 100), ("rifle", 1, 128), ("red_dot", 1, 24), ("scope", 1, 48), ("silencer", 1, 70), ("flashlight", 1, 40), ("mine", 2, 24)]),
    "garage": dict(name="Mechanic", hello="If it has an engine, I can keep it running.", sells=[("fuel_can", 1, 14), ("repair_kit", 1, 16), ("steel", 4, 24), ("wheel", 1, 14), ("battery", 1, 20), ("engine", 1, 48), ("chassis", 1, 56), ("rotor", 1, 90), ("old_tire", 2, 8), ("cable", 2, 12), ("circuit", 1, 26), ("generator", 1, 110), ("barricade_steel", 2, 20), ("bike", 1, 128)]),
    "doctor": dict(name="Doctor", hello="Sit down. Where does it hurt?", sells=[("bandage", 2, 10), ("medkit", 1, 32), ("painkillers", 1, 18), ("adrenaline", 1, 26), ("bread", 4, 6), ("cooked_beef", 3, 9), ("golden_apple", 1, 48), ("water_bucket", 1, 20), ("oak_sapling", 2, 6), ("torch", 16, 5)])}
# what every trader pays Scrap Metal for: (item, how many, scrap)
BUYS = [("rotten_flesh", 8, 1), ("steel", 4, 10), ("crude_oil", 1, 3), ("engine", 1, 14), ("battery", 1, 5), ("receiver", 1, 8), ("lens", 1, 2), ("pistol", 1, 16), ("pump", 1, 24), ("smg", 1, 20), ("rifle", 1, 40), ("iron_ingot", 4, 5), ("gold_ingot", 2, 6), ("diamond", 1, 12), ("emerald", 1, 8)]
# the game's own items in those lists: name, Bedrock picture
OTHER = {"rotten_flesh": ("Rotten Flesh", "items/rotten_flesh"), "bread": ("Bread", "items/bread"), "cooked_beef": ("Steak", "items/beef_cooked"), "golden_apple": ("Golden Apple", "items/apple_golden"), "water_bucket": ("Water Bucket", "items/bucket_water"), "oak_sapling": ("Oak Sapling", "blocks/sapling_oak"),
         "torch": ("Torch", "blocks/torch_on"), "iron_ingot": ("Iron Ingot", "items/iron_ingot"), "gold_ingot": ("Gold Ingot", "items/gold_ingot"), "diamond": ("Diamond", "items/diamond"), "emerald": ("Emerald", "items/emerald")}

def check(tabs):
    """Nobody may get rich by standing in a safe zone: buying, building at the bench and selling again must always lose scrap."""
    price = {k: p / n for t in TRADERS.values() for k, n, p in t["sells"]}; price["scrap"] = 1; pays = {k: p / n for k, n, p in BUYS}
    for k in pays: assert pays[k] < price.get(k, 1e9) * .75, k
    known = dict(price); known["steel"] = min(4, *(n / x for a, n, b, x in E.CRUSH if (a, b) == ("scrap", "metal_dust")))      # a bundle, or dust out of a crusher
    for _ in range(4):                                       # cheapest way to get everything that can be built from what is for sale
        for _, _, rs in tabs:
            for r, n, c in rs:
                if all(q in known for q in c): known[r] = min(known.get(r, 1e9), sum(known[q] * x for q, x in c.items()) * .75 / n)     # the Mechanics skill keeps a quarter of the materials
    for k, v in pays.items(): assert v <= known.get(k, 1e9), (k, v, known.get(k))

# ---- the crate under its parachute, in pixels: (from, size, paint). And the scout helicopter in black and red ----
CRATE = [((-7, 0, -7), (14, 14, 14), "crate"), ((-7.4, 0, -1.5), (14.8, 14.4, 3), "steel"), ((-1.5, 0, -7.4), (3, 14.4, 14.8), "steel")] + [((x, 14, z), (.6, 38, .6), "steel") for x in (-7, 6.4) for z in (-7, 6.4)] + [((-24 + i * 8, 48 + (0, 3, 5, 5, 3, 0)[i], -20), (8, 2, 40), "red" if i % 2 else "white") for i in range(6)]
def crate_sheet():
    r = random.Random(9); tex = Image.new("RGBA", (64, 64)); at = {}
    for i, m in enumerate(("crate", "red", "white", "steel")): tex.paste(C.panel(m, 16, 16, "north", r), (i * 16, 0)); at[m] = i * 16
    return at, tex
def repaint(im):
    im = im.copy(); px = im.load()
    for x in range(im.width):
        for y in range(im.height):
            a, b, d, o = px[x, y]
            if o: g = (a + b + d) / 3; px[x, y] = (int(min(255, g * .95 + 26)), int(g * .24), int(g * .22), o) if b > a > d and b - d > 18 else (int(g * .5), int(g * .5), int(g * .54), o)
    return im

def burnt(im, seed=3):
    """The paint of an aircraft after a crash: dark, sooty, with rust in places."""
    r = random.Random(seed); im = im.convert("RGBA").copy(); px = im.load(); soot = {}
    for x in range(im.width):
        for y in range(im.height):
            a, b, d, o = px[x, y]
            if not o: continue
            s = soot.setdefault((x // 5, y // 4), r.choice((.3, .36, .44, .55, .7))) * r.uniform(.9, 1.1); g = (a + b + d) / 3
            px[x, y] = (min(255, int((a * .5 + g * .5) * s + (26 if s > .6 else 6))), min(255, int((b * .5 + g * .5) * s + (8 if s > .6 else 4))), min(255, int((d * .5 + g * .5) * s + 4)), o)
    return im

# ---- skins: the zombies' 64x32 layout ----
LOOK = {   # skin, shirt, trousers, hair, extra
    "raider": ((196, 150, 118), (72, 74, 58), (58, 54, 46), (36, 34, 34)), "heavy": ((184, 138, 108), (52, 50, 48), (44, 42, 42), (30, 28, 28)), "guns": ((214, 168, 132), (58, 66, 84), (52, 46, 42), (70, 46, 30)), "garage": ((176, 124, 92), (170, 92, 38), (52, 62, 92), (30, 26, 24)),
    "survivor_1": ((202, 156, 124), (96, 62, 48), (54, 58, 70), (74, 48, 30)), "survivor_2": ((150, 104, 76), (66, 92, 104), (72, 64, 50), (24, 20, 20)), "survivor_3": ((226, 186, 156), (118, 112, 64), (44, 52, 62), (168, 118, 62)),
    "doctor": ((222, 180, 150), (226, 226, 220), (92, 104, 116), (150, 150, 150)), "guard": ((190, 142, 110), (70, 84, 58), (62, 66, 52), (44, 40, 34)), **F.LOOK}
RAIDER["loot"].append(F.SOULS["raider"]); HEAVY["loot"].append(F.SOULS["heavy"])
def skin(k):
    r = random.Random("person" + k); S, A, L, H = LOOK[k]; im = Image.new("RGBA", (64, 32)); px = im.load()
    def fill(p, f, y0, y1, c, x0=0, x1=99, j=6):
        u, v, w, h = U.faces(p)[f]
        for y in range(y0, min(y1, h)):
            for x in range(x0, min(x1, w)): n = r.randint(-j, j); px[u + x, v + y] = tuple(max(0, min(255, q + n)) for q in c) + (255,)
    dark = lambda c, s=.8: tuple(int(q * s) for q in c); side = ("front", "back", "left", "right")
    for p, c in (("head", S), ("body", A), ("arm", A), ("leg", L)):
        for f in U.faces(p): fill(p, f, 0, 99, dark(c) if f in ("bottom", "back") else c)
    for f in side: fill("arm", f, 9, 12, S); fill("leg", f, 9, 12, (44, 38, 34))
    fill("arm", "bottom", 0, 4, S)
    fill("head", "top", 0, 8, H); fill("head", "back", 0, 6, H); fill("head", "left", 0, 3, H); fill("head", "right", 0, 3, H); fill("head", "front", 0, 1, H)
    for x in (1, 5): fill("head", "front", 4, 5, (240, 240, 240), x, x + 2, 0)
    for x in (2, 5): fill("head", "front", 4, 5, (54, 74, 96), x, x + 1, 0)
    fill("head", "front", 6, 7, dark(S, .62), 3, 5)
    for f in side: fill("body", f, 10, 11, (40, 34, 30))                      # belt
    if k == "raider":                                                         # a red scarf over the face and an ammo vest
        for f in side: fill("head", f, 5, 8, (142, 34, 30)); fill("body", f, 2, 9, (50, 48, 42), 1 if f in ("front", "back") else 0, 7)
        for x in (2, 5): fill("body", "front", 5, 8, (92, 86, 62), x - 1, x + 1)
    if k == "heavy":                                                          # a steel helmet with a slit, plates on the chest, arms and legs
        for f in side: fill("head", f, 0, 4, (74, 78, 84)); fill("head", f, 5, 8, (92, 24, 22)); fill("body", f, 0, 10, (66, 70, 76)); fill("arm", f, 0, 5, (74, 78, 84)); fill("leg", f, 3, 7, (66, 70, 76))
        fill("head", "top", 0, 8, (84, 88, 94)); fill("body", "front", 2, 8, (92, 96, 102), 1, 7); fill("body", "front", 4, 5, (140, 30, 26), 1, 7)
    if k.startswith("survivor"):                                              # a backpack with straps, a bandage around one arm, dirt
        n = int(k[-1])
        for x in (1, 6): fill("body", "front", 0, 9, (62, 48, 34), x, x + 1)
        fill("body", "back", 1, 9, (84, 66, 44), 1, 7); fill("body", "back", 4, 5, (52, 40, 28), 1, 7); fill("body", "front", 2 + n, 4 + n, dark(A, .7), 3, 5)
        for f in side: fill("arm", f, 5, 7, (206, 196, 176) if n != 2 else dark(A, .72)); fill("leg", f, 5, 7, dark(L, .72))
        if n == 1: fill("head", "front", 5, 8, dark(H, .9), 1, 7, 8); fill("head", "front", 6, 7, dark(S, .6), 3, 5)
        if n == 2: [fill("head", f, 0, 2, (120, 44, 36)) for f in side]; fill("head", "top", 0, 8, (112, 40, 34))
        if n == 3: [fill("head", f, 0, 6, H) for f in ("left", "right", "back")]
    if k == "guns":
        for x in (1, 6): fill("body", "front", 0, 10, (96, 70, 44), x, x + 1)
        fill("head", "front", 5, 7, H, 2, 6); fill("head", "front", 6, 7, dark(S, .6), 3, 5)
    if k == "garage":                                                         # overalls
        for f in ("front", "back"): fill("body", f, 4, 12, L, 1, 7); [fill("body", f, 0, 4, L, x, x + 1) for x in (1, 6)]
        fill("body", "front", 6, 7, (36, 34, 34), 2, 5)
    if k == "doctor":
        fill("body", "front", 0, 12, (150, 178, 190), 3, 5); fill("body", "front", 3, 6, (196, 40, 40), 6, 7); fill("body", "front", 4, 5, (196, 40, 40), 5, 8)
        for f in side: fill("leg", f, 0, 4, dark(A, .94))
    if k in F.LOOK: F.dress(k, im, fill, dark, side)
    if k == "guard":                                                          # helmet
        for f in side: fill("head", f, 0, 3, (82, 94, 66))
        fill("head", "top", 0, 8, (88, 100, 70)); fill("body", "front", 1, 9, (54, 60, 46), 1, 7)
    return im
