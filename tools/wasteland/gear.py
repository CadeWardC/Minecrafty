"""Bombs and armor, shared by both editions: numbers, pictures and what armor looks like when somebody wears it."""
import random
from PIL import Image

# ---- things that are thrown or launched. speed in blocks a tick, drop = degrees the nose comes down every tick ----
# near = damage within half the radius, far = the rest of it, self = what people take at most. Blocks and barricades are safe
BOMBS = {
    "pipe_bomb": dict(name="Pipe Bomb", tip="It lands, beeps, zombies run to it, then it blows up", fuse=120, lure=28, crowd=24, speed=.95, drop=2.6, radius=4.5, near=40, far=26, self=10, heard=48),
    "molotov":   dict(name="Firebomb", tip="Throw it. The ground burns for 8 seconds", speed=.95, drop=2.6, radius=2.8, last=16, hurt=2, burn=5, self=2, heard=16),
    "grenade":   dict(name="Grenade", tip="For the Grenade Launcher", speed=1.7, drop=1, radius=5, near=60, far=30, self=12, heard=48),
}
# what a Rocket Launcher sends off. It flies almost straight
MISSILE = dict(name="Rocket", speed=2.4, drop=.1, radius=6, near=110, far=55, self=12, heard=48)
THROWN = ("pipe_bomb", "molotov"); WAIT = 20          # ticks between two throws
FLY = 100                                              # ticks a bomb flies at most

# ---- armor: protection like the game's own (iron is 2, 6, 5, 2) and how long it lasts ----
SLOTS = dict(helmet=("head", "Helmet"), chestplate=("chest", "Chestplate"), leggings=("legs", "Leggings"), boots=("feet", "Boots"))
ARMOR = {
    "scrap":   dict(name="Scrap", points=(2, 5, 4, 1), wear=(130, 190, 180, 150), tip="Rusty plates and leather"),
    "plastic": dict(name="Plastic", points=(3, 7, 5, 2), wear=(230, 340, 320, 270), tip="Light, and tougher than iron"),
    "titanium": dict(name="Titanium", points=(4, 8, 6, 3), wear=(480, 700, 660, 560), tip="The best there is"),
    "hazard":  dict(name="Hazard", points=(1, 4, 3, 1), wear=(140, 200, 190, 160), tip="All four pieces keep radiation out"),
}
PIECES = {f"{a}_{s}": dict(name=f"{d['name']} {SLOTS[s][1]}", set=a, piece=s, slot=SLOTS[s][0], points=d["points"][i], wear=d["wear"][i], tip=f"{d['tip']}. Armor {d['points'][i]}") for a, d in ARMOR.items() for i, s in enumerate(SLOTS)}

COL = {"scrap": ((122, 72, 44), (150, 158, 170), (70, 60, 54)), "plastic": ((54, 74, 92), (232, 150, 44), (32, 40, 50)), "titanium": ((168, 178, 192), (64, 120, 176), (52, 58, 70)), "hazard": ((226, 188, 40), (40, 42, 44), (28, 30, 32))}
FACES = lambda u, v, w, h, d: ((u + d, v, w, d), (u, v + d, d, h), (u + d, v + d, w, h), (u + d + w, v + d, d, h), (u + 2 * d + w, v + d, w, h))
def worn(a, legs):
    """The 64x32 sheet everybody's armor uses. Layer 1 is helmet, chest and boots, layer 2 the leggings."""
    r = random.Random(a + str(legs)); im = Image.new("RGBA", (64, 32)); px = im.load(); main, trim, dark = COL[a]
    def box(u, v, w, h, d, y0=0, y1=99, c=main):
        for i, (x, y, fw, fh) in enumerate(FACES(u, v, w, h, d)):
            for yy in range(y0 if i else 0, min(y1, fh) if i else fh):
                for xx in range(fw):
                    if i == 0 and y0 > 0: continue
                    n = r.randint(-9, 9) - (16 if yy == min(y1, fh) - 1 else 0) + (14 if yy == y0 else 0); px[x + xx, y + yy] = tuple(max(0, min(255, q + n)) for q in c) + (255,)
    def rect(x0, y0, x1, y1, c):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1): px[x, y] = c + (255,)
    if legs:
        box(16, 16, 8, 12, 4, 7); box(0, 16, 4, 12, 4, 0, 9); rect(16, 23, 39, 24, dark); rect(4, 24, 7, 25, trim); rect(5, 27, 6, 27, dark)
        return im
    box(0, 0, 8, 8, 8, 0, 6); rect(8, 12, 15, 13, (0, 0, 0)); rect(8, 12, 15, 13, dark)                       # helmet, with a slit to look through
    for x in range(10, 14): px[x, 12] = (0, 0, 0, 0)
    rect(11, 0, 12, 7, trim); rect(11, 8, 12, 10, trim)
    box(16, 16, 8, 12, 4, 0, 11); rect(20, 21, 27, 21, dark); rect(22, 23, 25, 25, trim); rect(32, 22, 39, 23, trim)
    box(40, 16, 4, 12, 4, 0, 5); rect(40, 24, 55, 24, trim)
    box(0, 16, 4, 12, 4, 7); rect(0, 27, 15, 27, trim)
    return im
KIT = {"pipe_bomb": 16, "molotov": 16, "grenade": 16, "ammo_fire": 64, "ammo_shock": 64, "ammo_ap": 64, "painkillers": 8, "adrenaline": 8, "plastic": 64, **{k: 1 for k in PIECES}}
