"""The benches: which one makes what, what they cost, and how they look. Shared by both editions."""
import random
from PIL import Image, ImageDraw

# key -> name, tooltip, menu color, its tabs. The Workbench comes out of a crafting table, the others out of the Workbench
BENCHES = {
    "workbench":    dict(name="Workbench", tip="A crafting table for parts, ammo, armor and defenses", color="gold", tabs=["Benches", "Armor", "Defenses", "Salvage", "Gun Parts", "Ammo", "Scopes", "Accessories", "Vehicle Parts", "Aircraft Parts", "Electric Parts"]),
    "gun_bench":    dict(name="Gunsmithing Wall", tip="Goes on a wall 4 blocks wide and 2 high", color="gold", tabs=["Guns"]),
    "attach_bench": dict(name="Attachment Bench", tip="Fits scopes and accessories to your gun", color="light_purple", tabs=[]),
    "garage_bench": dict(name="Garage Bench", tip="Puts cars, bikes and upgrades together", color="aqua", tabs=["Vehicles", "Car Upgrades"]),
    "air_bench":    dict(name="Aircraft Bench", tip="Puts planes and helicopters together", color="yellow", tabs=["Aircraft"]),
    "elec_bench":   dict(name="Electrical Bench", tip="Cables, lights, generators and machines", color="gold", tabs=["Power", "Machines", "Gadgets"]),
}
PICK_UP = {"java": "Place it, then right-click. Mine it to pick it up"}
BENCH_OF = {t: k for k, b in BENCHES.items() for t in b["tabs"]}

STEEL = [(62, 70, 82), (104, 116, 132), (150, 163, 180), (205, 216, 228)]; WOOD = [(64, 40, 22), (100, 66, 38), (138, 94, 56), (170, 122, 78)]; BRASS = [(110, 74, 24), (176, 128, 44), (222, 178, 74), (250, 226, 142)]
RED = [(92, 18, 18), (160, 32, 30), (206, 56, 46), (238, 112, 92)]; DARK = [(26, 28, 34), (46, 50, 58), (70, 76, 86), (104, 112, 124)]; BLUE = [(20, 42, 84), (32, 68, 124), (56, 104, 170), (150, 196, 240)]
GREEN = [(22, 58, 36), (36, 92, 56), (58, 130, 80), (110, 180, 120)]; PLUM = [(52, 38, 72), (82, 62, 110), (116, 92, 150), (176, 152, 208)]; YEL = [(120, 88, 14), (190, 144, 24), (236, 190, 48), (255, 230, 130)]; COPPER = [(110, 54, 32), (166, 86, 52), (206, 120, 78), (246, 176, 130)]; OLIVE = [(58, 66, 40), (86, 98, 58), (112, 126, 76), (156, 168, 112)]
PAINT = dict(metal=DARK, steel=STEEL, brass=BRASS, wood=WOOD, red=RED, blue=BLUE, glass=[(60, 120, 150), (96, 172, 206), (150, 214, 240), (226, 248, 255)], yellow=YEL, copper=COPPER, olive=OLIVE, plum=PLUM)

# what stands on top, in pixels: (from, to, paint)
PARTS = {
    "workbench": [((1, 16, 2), (6, 17, 6), "metal"), ((2, 17, 2), (5, 20, 4), "steel"), ((2, 17, 5), (5, 20, 6), "steel"), ((8, 16, 10), (15, 17, 11), "wood"), ((13, 16, 9), (15, 17.6, 12), "steel"), ((9, 16, 3), (14, 16.6, 6), "wood")],
    "attach_bench": [((2, 16, 6), (4, 18, 7), "metal"), ((8, 16, 6), (10, 18, 7), "metal"), ((1, 18, 5), (12, 20, 8), "metal"), ((.6, 17.7, 4.7), (2.6, 20.3, 8.3), "plum"), ((11, 17.7, 4.7), (13, 20.3, 8.3), "glass"), ((3, 16, 11), (6, 16.8, 14), "glass"), ((8, 16, 11), (13, 17, 13), "steel")],
    "garage_bench": [((2, 16, 3), (8, 20, 8), "steel"), ((2.5, 20, 3.5), (4.5, 21.5, 7.5), "red"), ((5.5, 20, 3.5), (7.5, 21.5, 7.5), "red"), ((8, 17.5, 4.5), (9.4, 19, 6.5), "brass"), ((10, 16, 9), (15, 18, 14), "metal"), ((11.5, 16, 10.5), (13.5, 18.3, 12.5), "steel"), ((2, 16, 11), (8, 16.7, 12), "steel")],
    "air_bench": [((7, 16, 7), (9, 18, 9), "metal"), ((1, 18, 7), (15, 18.7, 9), "yellow"), ((7, 18, 1), (9, 18.7, 15), "yellow"), ((7.2, 18, 7.2), (8.8, 19.6, 8.8), "red"), ((11, 16, 11), (15, 16.8, 15), "olive")],
    "elec_bench": [((2, 16, 2), (5, 20, 5), "copper"), ((2.8, 20, 2.8), (4.2, 21.4, 4.2), "steel"), ((8, 16, 2), (14, 19, 5), "metal"), ((9, 19, 3), (10, 19.8, 4), "red"), ((12, 19, 3), (13, 19.8, 4), "blue"), ((3, 16, 10), (8, 16.7, 14), "olive"), ((11, 16, 10), (13, 17, 12), "steel"), ((11.4, 17, 10.4), (12.6, 19.4, 11.6), "yellow")],
}
LOOK = {"workbench": (WOOD, WOOD, None), "attach_bench": (PLUM, DARK, PLUM), "garage_bench": (DARK, RED, RED), "air_bench": (BLUE, OLIVE, OLIVE), "elec_bench": (GREEN, STEEL, YEL)}      # top, sides, drawers

def textures(k):
    """Its pictures: top, side, front, and every paint its parts use."""
    rnd = random.Random("bench" + k); top, body, front = LOOK[k]; out = {}
    def base(c, j=6):
        im = Image.new("RGBA", (16, 16)); p = im.load()
        for x in range(16):
            for y in range(16): p[x, y] = tuple(max(0, min(255, q + rnd.randint(-j, j))) for q in c) + (255,)
        return im, ImageDraw.Draw(im)
    def R(d, x0, y0, x1, y1, c): d.rectangle((x0, y0, x1, y1), tuple(c) + (255,))
    im, d = base(STEEL[1] if k != "workbench" else WOOD[2]); R(d, 0, 0, 15, 0, STEEL[3] if k != "workbench" else WOOD[3]); R(d, 0, 15, 15, 15, STEEL[0] if k != "workbench" else WOOD[0])
    if k == "workbench":
        for y in (4, 8, 12): R(d, 0, y, 15, y, WOOD[0])
        for x, y in ((3, 2), (11, 6), (6, 10), (13, 13)): R(d, x, y, x + 1, y, WOOD[1])
    else:
        R(d, 1, 2, 14, 13, top[1])
        if k == "air_bench":                                  # a drawing of a plane
            R(d, 7, 3, 8, 12, top[3]); R(d, 3, 6, 12, 7, top[3]); R(d, 5, 11, 10, 11, top[3])
            for i in (3, 12): R(d, 2, i, 2, i, top[2]); R(d, 13, i, 13, i, top[2])
        elif k == "elec_bench":
            for a in ((2, 4, 9, 4), (9, 4, 9, 9), (4, 11, 13, 11), (4, 7, 4, 11), (12, 6, 12, 11)): R(d, *a, COPPER[2])
            for x, y in ((2, 4), (9, 9), (4, 7), (12, 6), (13, 11)): R(d, x, y, x, y, BRASS[3])
        else:
            for i in range(3, 14, 3): R(d, i, 2, i, 13, top[2])
            for i in range(4, 13, 3): R(d, 1, i, 14, i, top[2])
    out["top"] = im
    for n in ("side", "front"):
        im, d = base(body[1])
        edge = WOOD[0] if k == "workbench" else body[0]; R(d, 0, 0, 15, 2, body[2]); R(d, 0, 0, 15, 0, body[3]); R(d, 0, 3, 15, 3, edge); R(d, 0, 3, 1, 15, edge); R(d, 14, 3, 15, 15, edge); R(d, 0, 14, 15, 15, edge)
        if k == "workbench":
            if n == "front": R(d, 2, 9, 13, 10, WOOD[0]); R(d, 3, 4, 12, 8, WOOD[2]); R(d, 3, 4, 12, 4, WOOD[3]); R(d, 7, 6, 8, 6, STEEL[2]); R(d, 4, 12, 7, 13, RED[1]); R(d, 9, 11, 11, 13, STEEL[1])
            else: d.line((3, 13, 12, 5), WOOD[2] + (255,), 2); d.line((3, 5, 12, 13), WOOD[2] + (255,), 2)
        elif n == "front":
            if k == "elec_bench":
                R(d, 3, 4, 12, 13, STEEL[0]); R(d, 4, 5, 11, 12, DARK[1])
                for y in (6, 9): [R(d, x, y, x, y + 1, GREEN[3] if (x + y) % 3 else RED[2]) for x in (5, 7, 9)]
                for x in range(2, 14): R(d, x, 14, x, 15, YEL[2] if x % 4 < 2 else DARK[0])
            else:
                for y in (4, 7, 10): R(d, 3, y, 12, y + 2, front[2]); R(d, 3, y, 12, y, front[3]); R(d, 3, y + 2, 12, y + 2, front[0]); R(d, 6, y + 1, 9, y + 1, STEEL[3])
        elif k == "air_bench": R(d, 3, 6, 12, 7, YEL[2]); R(d, 7, 5, 8, 11, YEL[2]); R(d, 6, 11, 9, 11, YEL[2])
        elif k == "garage_bench": d.line((4, 12, 10, 6), STEEL[2] + (255,), 2); R(d, 10, 4, 12, 5, STEEL[3]); R(d, 10, 7, 12, 7, STEEL[3])
        elif k == "elec_bench": d.polygon([(9, 4), (4, 9), (7, 9), (6, 13), (12, 8), (8, 8)], YEL[2] + (255,))
        else: d.ellipse((4, 4, 11, 11), PLUM[3] + (255,)); d.ellipse((5, 5, 10, 10), DARK[1] + (255,)); R(d, 7, 4, 8, 11, PLUM[3]); R(d, 4, 7, 11, 8, PLUM[3])
        for x, y in ((0, 1), (15, 1), (0, 14), (15, 14)): R(d, x, y, x, y, STEEL[3])
        out[n] = im
    for p in dict.fromkeys(["metal"] + [q[2] for q in PARTS[k]]):
        im, d = base(PAINT[p][1]); R(d, 0, 0, 15, 0, PAINT[p][3]); R(d, 0, 1, 0, 15, PAINT[p][2]); out[p] = im
    return {f"{k}_{n}": im for n, im in out.items()}
