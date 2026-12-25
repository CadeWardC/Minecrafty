"""Zombie dogs and zombie birds, shared by both editions: numbers, skins and the bird's shape."""
import random
from PIL import Image

# pack = how many come together
BEASTS = {
    "dog":  dict(name="Zombie Dog", hp=10, speed=.38, damage=3, pack=(3, 4), loot=[("rotten_flesh", 60, 1, 2), ("bone", 50, 1, 2), ("leather", 30, 1, 1)]),
    "bird": dict(name="Zombie Bird", hp=6, speed=1.6, damage=2, pack=(2, 4), loot=[("feather", 80, 1, 3), ("rotten_flesh", 30, 1, 1)]),
}
# every so many seconds a pack turns up near everybody, with this chance in percent by day and at night, unless `most` are around within `near` blocks.
# distance = how far away they start, high = how far up birds do. horde = the chance that dogs run with a horde
WILD = dict(every=45, day=6, night=35, most=6, near=72, distance=30, high=18, horde=40, sees=48, leave=80)

FUR, SKIN, BONE, GORE, DARK = (92, 96, 78), (128, 142, 98), (206, 198, 172), (122, 34, 30), (44, 44, 40)
def dog():
    """The sheet every wolf uses, 64x32: a skinny, half bald one."""
    r = random.Random(5); im = Image.new("RGBA", (64, 32)); px = im.load()
    def box(u, v, w, h, d, c, bald=.16):
        for x, y, a, b in ((u + d, v, w, d), (u + d + w, v, w, d), (u, v + d, d, h), (u + d, v + d, w, h), (u + d + w, v + d, d, h), (u + 2 * d + w, v + d, w, h)):
            patch = [(r.randrange(a), r.randrange(b)) for _ in range(max(1, int(a * b * bald / 5)))]
            for i in range(a):
                for j in range(b):
                    q = SKIN if any(abs(i - k) + abs(j - m) < 2 for k, m in patch) else c; n = r.randint(-10, 10) - (12 if j == b - 1 else 0); px[x + i, y + j] = tuple(max(0, min(255, t + n)) for t in q) + (255,)
    def dot(c, *ps):
        for x, y in ps: px[x, y] = c + (255,)
    box(0, 0, 6, 6, 4, FUR); box(18, 14, 6, 9, 6, FUR, .4); box(21, 0, 8, 6, 7, tuple(q - 14 for q in FUR)); box(0, 18, 2, 8, 2, FUR, .3); box(9, 18, 2, 8, 2, tuple(q - 16 for q in FUR)); box(16, 14, 2, 2, 1, DARK, 0); box(0, 10, 3, 3, 4, SKIN, 0)
    dot(DARK, (4, 5), (5, 5), (8, 5), (9, 5)); dot((236, 60, 40), (4, 6), (5, 6), (8, 6), (9, 6)); dot((255, 176, 90), (5, 6), (8, 6)); dot(GORE, (6, 8), (7, 9), (6, 9), (4, 9), (9, 8))
    dot(DARK, (5, 14), (4, 10), (5, 10), (6, 10)); dot(GORE, (4, 15), (5, 15), (6, 15), (1, 16), (2, 16), (8, 16)); dot(BONE, (4, 16), (6, 16), (0, 16), (3, 16), (7, 16), (9, 16))
    for y in range(21, 28, 2):                                       # ribs on both sides
        for x in (*range(18, 23), *range(31, 36)): dot(BONE if (x + y) % 5 else GORE, (x, y)); dot(GORE, (x, y + 1))
    dot(GORE, (22, 9), (23, 9), (23, 10), (24, 10), (38, 8), (39, 9), (39, 10)); dot(BONE, (1, 26), (1, 27), (5, 25), (5, 26)); return im

# ---- the bird: boxes in pixels around its middle, it flies to low z. wing = which side, they flap ----
PAL = dict(feather=(74, 78, 66), dark=(46, 48, 44), light=(108, 110, 90), bone=(206, 198, 172), gore=(134, 38, 32), eye=(246, 70, 40), beak=(196, 150, 70), skin=(136, 146, 104))
BODY = [((-2.5, -2, -4), (2.5, 2, 4), "feather"), ((-2, -2.4, -3), (2, -1.6, 3), "light"), ((-2.6, -1, -1), (2.6, 1, 1.4), "gore"), ((-2.7, -.6, -.6), (2.7, 0, -.1), "bone"), ((-2.7, -.6, .5), (2.7, 0, 1), "bone"),
        ((-1.5, .4, -7), (1.5, 2.4, -4), "skin"), ((-2, .8, -10), (2, 4.4, -6.4), "skin"), ((-2.1, 2.6, -9), (2.1, 3.6, -8), "eye"), ((-1.6, 4.4, -9), (1.6, 5, -6.6), "dark"), ((-.8, 1.6, -13), (.8, 3, -10), "beak"), ((-.8, 1, -11.8), (.8, 1.5, -10), "gore"),
        ((-1.6, .4, 4), (1.6, 1.4, 8), "dark"), ((-2.6, .6, 7), (2.6, 1.2, 11), "feather"), ((-1.8, -4, 0), (-1, -2, .8), "beak"), ((1, -4, 0), (1.8, -2, .8), "beak"), ((-2, -4.4, -1.6), (-.8, -4, .8), "beak"), ((.8, -4.4, -1.6), (2, -4, .8), "beak")]
WING = [((2.4, .6, -3), (8, 1.6, 3), "feather"), ((2.4, .9, 3), (7, 1.4, 5.4), "dark"), ((8, .7, -2.4), (14, 1.5, 2.4), "feather"), ((8, .9, 2.4), (13, 1.3, 5), "dark"), ((7.4, .9, -3.6), (14.6, 1.6, -2.8), "bone"), ((14, .8, -1.8), (17, 1.3, 1.6), "dark")]      # the one on the high x side
HINGE, SIZE = (2.4, 1.1, 0), 1.25                                # where a wing turns, and how much larger than its pixels it is
def feathers():
    """32x32: a 4x2 grid of 8x8 swatches."""
    r = random.Random(9); im = Image.new("RGBA", (32, 32))
    for i, (k, c) in enumerate(PAL.items()):
        for x in range(8):
            for y in range(8): n = r.randint(-9, 9) - (14 if k in ("feather", "dark") and (x + y // 2) % 4 == 3 else 0); im.putpixel((i % 4 * 8 + x, i // 4 * 8 + y), tuple(max(0, min(255, q + n)) for q in c) + (255,))
    return im
def swatch(c): i = list(PAL).index(c); return i % 4 * 8, i // 4 * 8
