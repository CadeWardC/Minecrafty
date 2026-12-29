"""Draws every Wasteland texture as 16x16 pixel art. Used by both builders."""
import random
from PIL import Image, ImageDraw
from data import ITEMS
import guns, gear

STEEL = [(62, 70, 82), (104, 116, 132), (150, 163, 180), (205, 216, 228)]
RUST = [(74, 40, 26), (124, 66, 38), (168, 96, 54), (206, 138, 84)]
BRASS = [(110, 74, 24), (176, 128, 44), (222, 178, 74), (250, 226, 142)]
WOOD = [(64, 40, 22), (100, 66, 38), (138, 94, 56), (170, 122, 78)]
FAT = [(186, 150, 104), (228, 202, 156), (246, 230, 196), (255, 248, 228)]
RED = [(92, 18, 18), (160, 32, 30), (206, 56, 46), (238, 112, 92)]
DARK = [(26, 28, 34), (46, 50, 58), (70, 76, 86), (104, 112, 124)]
GREEN = [(22, 58, 36), (36, 92, 56), (58, 130, 80), (110, 180, 120)]

def outline(im):
    out = im.copy(); px, o = im.load(), out.load()
    for x in range(16):
        for y in range(16):
            if px[x, y][3]: continue
            near = [px[a, b] for a, b in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)) if 0 <= a < 16 and 0 <= b < 16 and px[a, b][3]]
            if near: o[x, y] = tuple(min(n[i] for n in near) * 2 // 5 for i in range(3)) + (255,)
    return out
def item(f):
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f(lambda x0, y0, x1, y1, c: d.rectangle((x0, y0, x1, y1), c + (255,)), d); return outline(im)

def scrap(r, d):
    r(3, 8, 9, 12, RUST[1]); r(3, 8, 8, 8, RUST[3]); r(4, 10, 6, 11, RUST[0]); r(7, 3, 12, 7, STEEL[1]); r(7, 3, 12, 3, STEEL[3]); r(9, 5, 10, 6, STEEL[0])
    r(10, 9, 13, 11, STEEL[2]); r(10, 11, 13, 12, STEEL[1]); r(4, 5, 5, 6, RUST[2]); r(8, 7, 8, 9, RUST[2])
def scrap_bundle(r, d):
    r(2, 3, 13, 13, RUST[1]); r(2, 3, 7, 7, STEEL[1]); r(3, 4, 5, 4, STEEL[3]); r(9, 4, 12, 7, RUST[2]); r(3, 10, 6, 12, RUST[2]); r(9, 9, 12, 12, STEEL[1]); r(10, 10, 11, 10, STEEL[2])
    r(2, 8, 13, 8, BRASS[1]); r(8, 3, 8, 13, BRASS[1]); r(7, 7, 9, 9, BRASS[3])
def rope(r, d):
    for y in (4, 7, 10): d.ellipse((2, y - 2, 13, y + 3), None, (206, 172, 112, 255)); d.arc((2, y - 2, 13, y + 3), 190, 300, (238, 212, 158, 255)); d.arc((2, y - 2, 13, y + 3), 20, 150, (150, 118, 70, 255))
    r(11, 11, 13, 13, (206, 172, 112)); r(13, 13, 14, 14, (150, 118, 70)); r(7, 2, 8, 13, (172, 60, 48)); r(7, 2, 7, 13, (206, 92, 70))
def steel_blend(r, d):
    r(4, 9, 12, 12, DARK[1]); r(5, 6, 11, 9, DARK[2]); r(7, 4, 9, 6, DARK[2])
    for x, y, c in ((5, 10, RUST[3]), (8, 7, RUST[3]), (10, 10, RUST[2]), (7, 11, STEEL[3]), (8, 5, STEEL[2]), (6, 8, STEEL[2]), (11, 11, STEEL[2]), (9, 9, STEEL[3]), (10, 7, RUST[2])): r(x, y, x, y, c)
def steel(r, d):
    d.polygon([(2, 10), (5, 5), (13, 5), (10, 10)], STEEL[2] + (255,)); d.polygon([(2, 10), (10, 10), (10, 12), (2, 12)], STEEL[1] + (255,)); d.polygon([(10, 10), (13, 5), (13, 8), (10, 12)], STEEL[0] + (255,))
    d.line((5, 6, 11, 6), STEEL[3] + (255,)); r(3, 10, 9, 10, STEEL[3])
def fat(r, d):
    r(4, 5, 11, 11, FAT[1]); r(3, 7, 12, 10, FAT[1]); r(5, 4, 9, 6, FAT[2]); r(4, 6, 6, 7, FAT[3]); r(5, 11, 11, 12, FAT[0]); r(9, 8, 11, 9, (226, 150, 132)); r(5, 9, 7, 9, (232, 170, 148))
def meat_scraps(r, d):
    dark, mid, lit, fat = (96, 44, 32, 255), (146, 72, 46, 255), (190, 108, 70, 255), (232, 200, 160, 255)
    d.polygon([(1, 11), (3, 8), (7, 8), (9, 10), (7, 13), (3, 13)], mid); d.line((3, 8, 7, 8), lit); d.line((2, 12, 6, 13), dark); d.line((3, 10, 6, 11), fat)      # three torn pieces
    d.polygon([(5, 5), (8, 2), (11, 2), (12, 5), (9, 7), (6, 7)], mid); d.line((8, 2, 11, 2), lit); d.line((6, 7, 9, 7), dark); d.line((7, 5, 10, 4), fat)
    d.polygon([(9, 9), (12, 7), (14, 9), (14, 12), (11, 13), (10, 12)], mid); d.line((10, 8, 12, 7), lit); d.line((11, 13, 14, 12), dark); d.line((12, 9, 12, 11), fat)
def can(body, mark):
    def f(r, d):
        r(3, 5, 12, 13, body[1]); r(3, 5, 4, 13, body[2]); r(12, 5, 12, 13, body[0]); r(4, 3, 8, 3, body[2]); r(4, 4, 4, 4, body[1]); r(8, 4, 8, 4, body[1]); r(10, 2, 12, 4, STEEL[1]); r(10, 2, 12, 2, STEEL[3])
        if mark: r(6, 7, 10, 11, mark[0]); r(7, 8, 9, 10, mark[1]); r(8, 7, 8, 7, mark[1])
        else: d.line((6, 7, 10, 11), body[0] + (255,)); d.line((10, 7, 6, 11), body[0] + (255,))
    return f
def barrel(r, d):
    for i in range(10): r(3 + i, 12 - i, 4 + i, 13 - i, STEEL[1]); r(3 + i, 11 - i, 3 + i, 12 - i, STEEL[3 if i % 4 == 0 else 2])
    r(12, 2, 13, 3, DARK[1]); r(3, 11, 5, 13, DARK[2])
def receiver(r, d):
    r(2, 5, 13, 9, STEEL[1]); r(2, 5, 13, 5, STEEL[3]); r(7, 6, 11, 7, DARK[1]); r(3, 10, 5, 12, STEEL[0]); r(8, 10, 10, 11, STEEL[0]); r(3, 7, 4, 8, STEEL[2]); r(13, 6, 13, 7, DARK[0])
def trigger(r, d):
    r(3, 4, 12, 6, STEEL[1]); r(3, 4, 12, 4, STEEL[3]); d.arc((4, 5, 12, 13), 0, 180, STEEL[2] + (255,)); r(4, 7, 4, 9, STEEL[2]); r(12, 7, 12, 9, STEEL[1]); r(8, 7, 8, 9, BRASS[2]); r(7, 9, 7, 10, BRASS[2])
def stock(r, d):
    d.polygon([(2, 6), (6, 5), (13, 4), (13, 7), (8, 8), (5, 12), (2, 12)], WOOD[2] + (255,)); d.line((3, 7, 12, 5), WOOD[3] + (255,)); d.line((3, 10, 5, 9), WOOD[1] + (255,)); r(2, 6, 2, 12, DARK[2])
def magazine(r, d):
    d.polygon([(5, 4), (10, 4), (12, 13), (7, 13)], DARK[2] + (255,)); d.line((6, 5, 8, 12), DARK[3] + (255,)); r(5, 3, 10, 3, BRASS[2]); r(5, 2, 9, 2, BRASS[3]); d.line((9, 6, 10, 11), DARK[1] + (255,))
def lens(r, d):
    d.ellipse((2, 2, 13, 13), DARK[2] + (255,)); d.ellipse((4, 4, 11, 11), (86, 170, 210, 255)); r(5, 6, 6, 7, (210, 244, 255)); r(7, 5, 7, 5, (210, 244, 255)); r(9, 9, 10, 9, (52, 116, 164))
def rounds(xs, top, w, tip, case=BRASS):
    def f(r, d):
        for x in xs:
            r(x, top, x + w - 1, 13, case[1]); r(x, top, x, 13, case[2]); r(x, 13, x + w - 1, 13, case[0]); r(x, top - 3, x + w - 1, top - 1, tip[1]); r(x, top - 2, x, top - 1, tip[3])
            if w > 2: r(x, top - 3, x, top - 3, tip[1]); r(x + 1, top - 4, x + 1, top - 4, tip[2])
    return f
def shell(r, d):
    for x in (3, 9): r(x, 3, x + 3, 9, RED[1]); r(x, 3, x, 9, RED[3]); r(x, 3, x + 3, 3, RED[2]); r(x, 10, x + 3, 13, BRASS[1]); r(x, 10, x, 13, BRASS[3])
def engine(r, d):
    r(3, 6, 12, 12, STEEL[1]); r(3, 6, 12, 6, STEEL[3]); r(4, 3, 6, 5, RED[1]); r(9, 3, 11, 5, RED[1]); r(4, 3, 6, 3, RED[3]); r(9, 3, 11, 3, RED[3]); d.ellipse((5, 7, 10, 12), DARK[1] + (255,)); r(7, 9, 8, 10, STEEL[3]); r(13, 8, 13, 10, BRASS[1])
def wheel(r, d):
    d.ellipse((1, 1, 14, 14), DARK[1] + (255,)); d.ellipse((4, 4, 11, 11), STEEL[1] + (255,)); r(7, 4, 8, 11, STEEL[2]); r(4, 7, 11, 8, STEEL[2]); r(7, 7, 8, 8, DARK[0])
    for x, y in ((7, 1), (1, 7), (14, 7), (7, 14), (3, 3), (12, 12), (12, 3), (3, 12)): r(x, y, x, y, DARK[3])
def battery(r, d):
    r(2, 5, 13, 12, DARK[2]); r(2, 5, 13, 6, DARK[3]); r(3, 3, 4, 4, RED[2]); r(11, 3, 12, 4, (70, 120, 200)); r(3, 9, 5, 9, RED[3]); r(4, 8, 4, 10, RED[3]); r(10, 9, 12, 9, STEEL[3]); r(7, 8, 8, 11, BRASS[2])
def chassis(r, d):
    r(4, 1, 5, 14, STEEL[1]); r(10, 1, 11, 14, STEEL[1]); r(4, 1, 4, 14, STEEL[3])
    for y in (3, 8, 12): r(2, y, 13, y + 1, STEEL[2] if y == 8 else STEEL[0])
    r(10, 1, 10, 14, STEEL[2])
def wing(r, d):
    d.polygon([(1, 9), (11, 2), (14, 5), (5, 13)], fill=(104, 116, 74, 255)); d.line((1, 9, 11, 2), (150, 162, 112, 255)); d.line((2, 10, 5, 13), STEEL[1] + (255,)); d.line((5, 13, 14, 5), (72, 82, 50, 255)); r(7, 7, 8, 7, STEEL[3]); r(10, 5, 10, 5, STEEL[3]); r(4, 10, 4, 10, STEEL[3])
def propeller(r, d):
    d.polygon([(7, 7), (3, 1), (6, 1), (9, 7)], fill=STEEL[1] + (255,)); d.polygon([(6, 8), (9, 14), (12, 14), (9, 8)], fill=STEEL[2] + (255,)); r(4, 1, 5, 2, BRASS[2]); r(10, 13, 11, 14, BRASS[2]); r(6, 6, 9, 9, DARK[2]); r(7, 7, 8, 8, STEEL[3])
def rotor(r, d):
    d.line((1, 2, 14, 13), DARK[2] + (255,), 2); d.line((1, 13, 14, 2), DARK[3] + (255,), 2); r(6, 6, 9, 9, STEEL[1]); r(7, 7, 8, 8, STEEL[3]); r(1, 1, 2, 2, RED[2]); r(13, 13, 14, 14, RED[2]); r(1, 13, 2, 14, RED[2]); r(13, 1, 14, 2, RED[2])
def repair_kit(r, d):
    r(2, 6, 13, 13, RED[1]); r(2, 6, 13, 6, RED[3]); r(5, 4, 10, 4, DARK[3]); r(5, 5, 5, 5, DARK[3]); r(10, 5, 10, 5, DARK[3]); r(2, 9, 13, 9, RED[0]); d.line((5, 12, 9, 8), STEEL[3] + (255,)); r(9, 7, 10, 8, STEEL[3]); r(7, 9, 8, 10, BRASS[2])
def bandage(r, d):
    d.ellipse((2, 4, 11, 13), (232, 224, 206, 255)); d.ellipse((5, 7, 8, 10), (176, 164, 142, 255)); d.arc((3, 5, 10, 12), 0, 300, (204, 194, 172, 255)); r(9, 11, 13, 13, (232, 224, 206)); r(9, 13, 13, 13, (190, 178, 154)); r(4, 5, 6, 5, (250, 246, 236)); r(12, 11, 12, 12, RED[2])
def medkit(r, d):
    r(1, 5, 14, 13, (226, 224, 216)); r(1, 5, 14, 5, (250, 249, 244)); r(1, 13, 14, 13, (168, 164, 154)); r(5, 3, 10, 3, DARK[3]); r(5, 4, 5, 4, DARK[3]); r(10, 4, 10, 4, DARK[3]); r(7, 6, 8, 12, RED[2]); r(5, 8, 10, 9, RED[2]); r(7, 6, 7, 6, RED[3])
def old_tire(r, d):
    d.ellipse((1, 2, 14, 13), DARK[1] + (255,)); d.ellipse((5, 5, 10, 10), (0, 0, 0, 0)); d.arc((2, 3, 13, 12), 180, 300, DARK[3] + (255,))
    for x, y in ((7, 2), (1, 7), (14, 7), (7, 13), (3, 4), (12, 11), (12, 4), (3, 11)): r(x, y, x, y, DARK[2])
def rubber(r, d):
    d.polygon([(2, 9), (6, 5), (13, 5), (9, 9)], DARK[2] + (255,)); r(2, 9, 9, 12, DARK[1]); d.polygon([(10, 9), (13, 6), (13, 9), (10, 12)], DARK[0] + (255,)); d.line((3, 9, 7, 5), DARK[3] + (255,))
def silicon_mix(r, d):
    r(3, 9, 12, 12, (206, 184, 128)); r(5, 6, 10, 8, (222, 204, 150)); r(7, 4, 8, 5, (236, 222, 176))
    for x, y in ((5, 10), (8, 7), (10, 11), (7, 9), (11, 10), (4, 12), (9, 9)): r(x, y, x, y, DARK[1])
def silicon(r, d):
    d.polygon([(3, 11), (5, 4), (9, 2), (13, 6), (12, 12), (7, 13)], (92, 102, 124, 255)); d.polygon([(5, 4), (9, 2), (8, 7)], (186, 198, 220, 255)); d.polygon([(8, 7), (13, 6), (12, 12)], (64, 72, 92, 255)); d.line((5, 4, 8, 7), (220, 230, 246, 255)); d.line((8, 7, 7, 12), (140, 152, 176, 255))
def acid(r, d):
    r(6, 2, 9, 3, DARK[3]); r(6, 4, 9, 5, (190, 214, 206)); r(4, 6, 11, 13, (190, 214, 206)); r(5, 8, 10, 12, (150, 220, 60)); r(5, 8, 10, 8, (206, 250, 120)); r(8, 10, 8, 10, (226, 255, 160)); r(6, 11, 6, 11, (226, 255, 160))
def copper_wire(r, d):
    for y in (4, 7, 10): d.ellipse((2, y - 2, 13, y + 3), None, (198, 108, 66, 255)); d.arc((2, y - 2, 13, y + 3), 190, 300, (246, 170, 120, 255))
    d.line((12, 11, 14, 14), (150, 76, 44, 255))
def circuit(r, d):
    r(2, 3, 13, 12, GREEN[1]); r(2, 3, 13, 3, GREEN[2]); r(6, 6, 9, 9, DARK[0]); r(7, 7, 7, 7, DARK[3])
    for a in ((3, 5, 5, 5), (3, 5, 3, 10), (10, 7, 12, 7), (12, 7, 12, 11), (7, 10, 7, 11), (4, 11, 7, 11)): r(*a, BRASS[2])
    r(11, 4, 12, 5, RED[2]); r(4, 8, 4, 9, STEEL[3])
def cable(r, d):
    d.ellipse((2, 3, 12, 13), None, DARK[1] + (255,), 3); d.arc((3, 4, 11, 12), 180, 290, DARK[3] + (255,)); r(11, 11, 13, 12, DARK[1]); r(13, 11, 14, 12, (240, 160, 100)); r(6, 2, 8, 6, BRASS[1]); r(6, 2, 6, 6, BRASS[3])
def metal_dust(r, d):
    d.polygon([(1, 13), (5, 7), (8, 5), (11, 8), (14, 13)], STEEL[1] + (255,)); d.polygon([(4, 11), (7, 6), (9, 8), (7, 12)], STEEL[2] + (255,))
    for x, y in ((8, 6), (6, 9), (10, 10), (4, 12), (12, 12), (8, 12), (7, 7)): r(x, y, x, y, STEEL[3])
    for x, y in ((9, 9), (5, 11), (11, 12), (3, 13)): r(x, y, x, y, RUST[2] if len(RUST) > 2 else RUST[0])
def raw_titanium(r, d):
    d.polygon([(2, 9), (4, 4), (9, 3), (13, 7), (12, 12), (6, 13)], (112, 118, 132, 255)); d.polygon([(4, 4), (9, 3), (7, 8)], (176, 186, 204, 255))
    for x, y in ((5, 8), (9, 6), (10, 10), (7, 11), (4, 10)): r(x, y, x + 1, y, (226, 234, 246))
def titanium(r, d):
    d.polygon([(2, 10), (5, 5), (13, 5), (10, 10)], (208, 218, 232, 255)); d.polygon([(2, 10), (10, 10), (10, 12), (2, 12)], (150, 164, 188, 255)); d.polygon([(10, 10), (13, 5), (13, 8), (10, 12)], (108, 122, 148, 255)); d.line((5, 6, 11, 6), (246, 250, 255, 255)); r(4, 11, 7, 11, (92, 150, 210))
def uranium(r, d):
    d.polygon([(3, 10), (4, 5), (8, 2), (12, 5), (13, 10), (8, 13)], (62, 140, 40, 255)); d.polygon([(4, 5), (8, 2), (8, 7)], (170, 250, 110, 255)); d.polygon([(8, 7), (12, 5), (13, 10)], (104, 206, 60, 255)); d.polygon([(8, 7), (13, 10), (8, 13)], (44, 100, 30, 255)); r(6, 6, 6, 7, (226, 255, 190))
def uranium_rod(r, d):
    r(5, 1, 10, 2, STEEL[2]); r(5, 13, 10, 14, STEEL[1]); r(6, 3, 9, 12, (120, 236, 70)); r(6, 3, 6, 12, (206, 255, 150)); r(9, 3, 9, 12, (60, 150, 40)); r(5, 7, 10, 8, STEEL[1])
def spiked_ram(r, d):
    r(2, 9, 13, 12, STEEL[1]); r(2, 9, 13, 9, STEEL[3]); r(3, 13, 4, 14, DARK[2]); r(11, 13, 12, 14, DARK[2])
    for x in (2, 6, 10): d.polygon([(x, 8), (x + 3, 8), (x + 1, 2)], STEEL[2] + (255,)); r(x + 1, 3, x + 1, 7, STEEL[3])
def armor_plates(r, d):
    r(3, 2, 14, 10, STEEL[0]); r(1, 5, 12, 13, STEEL[1]); r(1, 5, 12, 5, STEEL[3]); r(1, 5, 1, 13, STEEL[2])
    for x, y in ((3, 7), (10, 7), (3, 11), (10, 11)): r(x, y, x, y, STEEL[3])
    r(5, 9, 8, 9, DARK[2])
def nitro(r, d):
    r(4, 5, 10, 14, (46, 108, 206)); r(4, 5, 5, 14, (104, 164, 246)); r(10, 6, 10, 14, (28, 72, 150)); r(5, 3, 9, 4, (46, 108, 206)); r(6, 1, 8, 2, STEEL[2]); r(9, 1, 12, 1, STEEL[3]); r(4, 8, 10, 11, (232, 232, 226)); r(6, 9, 8, 10, RED[2])
def roof_gun(r, d):
    r(1, 4, 9, 5, STEEL[2]); r(1, 7, 9, 8, STEEL[1]); r(8, 3, 14, 9, DARK[2]); r(8, 3, 14, 3, DARK[3]); r(10, 10, 12, 12, DARK[1]); r(7, 13, 15, 14, STEEL[1]); r(1, 4, 1, 5, DARK[0]); r(1, 7, 1, 8, DARK[0])
def plastic(r, d):
    d.polygon([(2, 9), (7, 5), (14, 6), (9, 11)], fill=(214, 222, 230, 255)); d.polygon([(2, 9), (9, 11), (9, 13), (2, 11)], fill=(160, 174, 190, 255)); d.polygon([(9, 11), (14, 6), (14, 8), (9, 13)], fill=(128, 144, 164, 255)); d.line((4, 8, 8, 6), fill=(255, 255, 255, 255))
    d.polygon([(5, 5), (9, 2), (13, 3), (10, 5)], fill=(238, 152, 50, 255)); d.line((6, 4, 9, 2), fill=(255, 206, 130, 255))
def painkillers(r, d):
    r(4, 5, 11, 14, (232, 140, 44)); r(4, 5, 5, 14, (255, 186, 96)); r(11, 5, 11, 14, (170, 92, 22)); r(3, 2, 12, 4, (240, 240, 236)); r(3, 4, 12, 4, (176, 178, 174)); r(4, 8, 11, 11, (244, 242, 234)); r(6, 9, 9, 10, RED[2])
def adrenaline(r, d):
    d.line((3, 13, 5, 11), fill=(210, 220, 230, 255)); d.polygon([(4, 10), (9, 5), (11, 7), (6, 12)], fill=(120, 230, 90, 255)); d.line((5, 10, 9, 6), fill=(206, 255, 170, 255)); d.line((8, 4, 12, 8), fill=STEEL[2] + (255,), width=2); d.line((11, 5, 13, 3), fill=STEEL[3] + (255,), width=2); d.line((11, 1, 15, 5), fill=RED[2] + (255,), width=2)
def pipe_bomb(r, d):
    d.polygon([(2, 10), (9, 3), (12, 6), (5, 13)], fill=STEEL[1] + (255,)); d.line((3, 10, 9, 4), fill=STEEL[3] + (255,)); d.line((2, 9, 6, 13), fill=DARK[2] + (255,), width=2); d.line((8, 3, 12, 7), fill=DARK[2] + (255,), width=2); d.line((5, 7, 8, 10), fill=RED[2] + (255,)); d.line((7, 5, 10, 8), fill=RED[2] + (255,)); d.line((11, 4, 13, 1), fill=BRASS[2] + (255,)); r(13, 1, 14, 2, (255, 200, 80))
def molotov(r, d):
    r(5, 7, 10, 14, (92, 140, 70)); r(5, 7, 6, 14, (150, 200, 120)); r(5, 10, 10, 14, (200, 132, 40)); r(5, 10, 6, 14, (240, 180, 80)); r(7, 4, 8, 6, (92, 140, 70)); r(6, 2, 9, 4, (232, 226, 206)); r(7, 0, 9, 2, (255, 150, 40)); r(8, 1, 8, 1, (255, 236, 130))
def grenade(r, d):
    r(5, 6, 10, 11, (94, 116, 70)); r(5, 6, 6, 11, (140, 164, 108)); r(6, 3, 9, 5, BRASS[2]); r(7, 2, 8, 2, BRASS[3]); r(5, 8, 10, 8, (214, 180, 60)); r(5, 12, 10, 14, STEEL[1]); r(5, 12, 6, 14, STEEL[3])
def worn(a, piece):
    main, trim, dark = ([tuple(max(0, min(255, int(q * k))) for q in c) for k in (.6, 1, 1.35)] for c in gear.COL[a])
    def f(r, d):
        if piece == "helmet": r(3, 4, 12, 11, main[1]); r(4, 3, 11, 3, main[2]); r(3, 4, 4, 11, main[2]); r(5, 8, 10, 11, dark[1]); r(5, 8, 10, 8, dark[0]); r(7, 3, 8, 7, trim[1])
        elif piece == "chestplate": r(2, 3, 13, 6, main[1]); r(4, 3, 11, 13, main[1]); r(2, 3, 5, 3, main[2]); r(10, 3, 13, 3, main[2]); r(6, 3, 9, 4, (0, 0, 0)); d.rectangle((6, 3, 9, 4), fill=(0, 0, 0, 0)); r(6, 7, 9, 9, trim[1]); r(4, 11, 11, 11, dark[1]); r(4, 5, 4, 13, main[2]); r(11, 5, 11, 13, main[0])
        elif piece == "leggings": r(4, 2, 11, 5, main[1]); r(4, 2, 11, 2, dark[1]); r(4, 5, 6, 13, main[1]); r(9, 5, 11, 13, main[1]); r(4, 3, 4, 13, main[2]); r(11, 3, 11, 13, main[0]); r(4, 9, 6, 10, trim[1]); r(9, 9, 11, 10, trim[1])
        else: r(3, 6, 6, 12, main[1]); r(9, 6, 12, 12, main[1]); r(2, 10, 6, 12, main[1]); r(9, 10, 13, 12, main[1]); r(3, 6, 6, 6, trim[1]); r(9, 6, 12, 6, trim[1]); r(2, 13, 6, 13, dark[1]); r(9, 13, 13, 13, dark[1])
    return f
def rifled_barrel(r, d):
    for i in range(10): r(3 + i, 12 - i, 5 + i, 14 - i, DARK[2] if i % 3 else BRASS[2]); r(3 + i, 11 - i, 3 + i, 12 - i, STEEL[3])
    r(12, 2, 14, 4, DARK[0]); r(13, 3, 13, 3, STEEL[3]); r(2, 12, 5, 14, STEEL[1])
def bolt(r, d):
    r(1, 6, 11, 9, STEEL[2]); r(1, 6, 11, 6, STEEL[3]); r(1, 9, 11, 9, STEEL[0]); r(12, 5, 14, 10, DARK[2]); r(12, 5, 14, 5, DARK[3]); r(4, 7, 7, 8, DARK[1]); d.line((10, 10, 8, 13), STEEL[2] + (255,), 2); r(6, 12, 8, 14, DARK[1]); r(6, 12, 7, 12, DARK[3])
def cog(d, x, y, n, c):
    d.ellipse((x - n, y - n, x + n, y + n), c[1] + (255,)); q = n + 1
    for a, b in ((0, -q), (0, q), (-q, 0), (q, 0), (-n, -n), (n, n), (-n, n), (n, -n)): d.point((x + a, y + b), c[2] + (255,))
    d.ellipse((x - 1, y - 1, x + 1, y + 1), DARK[0] + (255,)); d.arc((x - n, y - n, x + n, y + n), 180, 290, c[3] + (255,))
def gearbox(r, d): r(1, 4, 14, 14, DARK[1]); r(1, 4, 14, 4, DARK[3]); r(1, 14, 14, 14, DARK[0]); cog(d, 5, 9, 3, STEEL); cog(d, 11, 9, 2, BRASS); r(7, 1, 8, 4, STEEL[2]); r(6, 1, 9, 1, RED[2])
def suspension(r, d):
    r(7, 1, 8, 14, STEEL[2]); r(6, 1, 9, 2, DARK[2]); r(6, 13, 9, 14, DARK[2])
    for y in (4, 6, 8, 10): d.line((4, y + 1, 11, y), RED[2] + (255,)); r(4, y + 1, 4, y + 1, RED[1]); r(11, y, 11, y, RED[3])
def v8(r, d):
    r(3, 8, 12, 13, STEEL[1]); r(3, 8, 12, 8, STEEL[3]); d.polygon([(1, 7), (4, 2), (7, 4), (5, 9)], RED[1] + (255,)); d.polygon([(14, 7), (11, 2), (8, 4), (10, 9)], RED[1] + (255,)); d.line((1, 7, 4, 2), RED[3] + (255,)); d.line((8, 4, 11, 2), RED[3] + (255,)); r(6, 1, 9, 3, DARK[2]); r(6, 1, 9, 1, DARK[3]); d.ellipse((5, 8, 10, 13), DARK[1] + (255,)); r(7, 10, 8, 11, BRASS[2])
def turbine(r, d):
    r(3, 3, 14, 12, STEEL[1]); r(3, 3, 14, 3, STEEL[3]); r(3, 12, 14, 12, STEEL[0]); d.ellipse((0, 2, 8, 13), DARK[1] + (255,)); r(12, 5, 15, 10, RUST[2]); r(14, 6, 15, 9, RUST[3])
    for a in ((4, 3, 4, 12), (1, 7, 7, 8), (2, 4, 6, 11), (6, 4, 2, 11)): d.line(a, STEEL[2] + (255,))
    r(3, 7, 5, 8, BRASS[2])
def landing_gear(r, d):
    r(7, 1, 8, 9, STEEL[2]); d.line((3, 1, 7, 6), STEEL[1] + (255,)); r(2, 0, 11, 1, DARK[2]); r(4, 9, 11, 10, STEEL[1])
    for x in (1, 10): d.ellipse((x, 9, x + 5, 14), DARK[1] + (255,)); r(x + 2, 11, x + 3, 12, STEEL[3])
def control_panel(r, d):
    r(1, 3, 14, 12, DARK[2]); r(1, 3, 14, 3, DARK[3]); r(1, 12, 14, 12, DARK[0]); r(4, 13, 11, 14, DARK[1])
    for x in (2, 7): d.ellipse((x, 4, x + 4, 8), (224, 228, 220, 255)); d.line((x + 2, 6, x + 3, 5), RED[2] + (255,))
    r(12, 5, 13, 7, (90, 200, 220)); r(2, 10, 3, 10, RED[2]); r(5, 10, 6, 10, GREEN[3]); r(8, 10, 9, 10, BRASS[2]); r(11, 9, 13, 10, STEEL[2])
def motor(r, d):
    r(3, 4, 12, 12, (52, 104, 150)); r(3, 4, 12, 4, (124, 178, 220)); r(3, 12, 12, 12, (28, 62, 96)); r(12, 7, 15, 9, STEEL[2]); r(12, 7, 15, 7, STEEL[3]); r(1, 5, 3, 11, DARK[2]); r(4, 13, 6, 14, DARK[1]); r(9, 13, 11, 14, DARK[1])
    for x in (5, 7, 9): r(x, 6, x, 10, (28, 62, 96))
    r(6, 2, 8, 3, (206, 120, 78))
def transformer(r, d):
    r(2, 4, 13, 14, STEEL[0]); r(2, 4, 13, 4, STEEL[2])
    for x in (4, 9):
        r(x, 6, x + 2, 12, (166, 86, 52))
        for y in (6, 8, 10, 12): r(x, y, x + 2, y, (246, 176, 130))
        r(x + 1, 1, x + 1, 4, (232, 232, 226)); r(x, 2, x + 2, 2, (180, 184, 180))
def rc_car(r, d):
    r(1, 7, 14, 10, RED[2]); r(1, 7, 14, 7, RED[3]); r(5, 4, 11, 7, RED[1]); r(6, 5, 10, 6, (150, 206, 230)); r(1, 10, 14, 10, RED[0]); r(13, 1, 13, 6, STEEL[2]); r(12, 1, 13, 1, STEEL[3])
    for x in (2, 10): d.ellipse((x, 9, x + 4, 13), DARK[1] + (255,)); r(x + 2, 11, x + 2, 11, STEEL[3])
    r(2, 5, 4, 7, DARK[2]); r(3, 5, 3, 5, BRASS[3])
def drone(r, d):
    r(1, 4, 5, 4, STEEL[3]); r(10, 4, 14, 4, STEEL[3]); r(3, 4, 3, 7, STEEL[1]); r(12, 4, 12, 7, STEEL[1]); r(3, 7, 12, 8, STEEL[1]); r(5, 6, 10, 10, DARK[2]); r(5, 6, 10, 6, DARK[3]); r(7, 9, 8, 11, (90, 200, 220)); r(7, 9, 7, 9, (226, 248, 255))
    r(4, 11, 4, 13, STEEL[1]); r(11, 11, 11, 13, STEEL[1]); r(3, 13, 5, 13, STEEL[2]); r(10, 13, 12, 13, STEEL[2]); r(9, 7, 9, 7, RED[3])
def zip_line(r, d):
    d.line((0, 2, 15, 6), STEEL[2] + (255,)); d.line((0, 3, 15, 7), STEEL[0] + (255,)); d.ellipse((5, 2, 10, 7), BRASS[2] + (255,)); r(7, 4, 8, 5, BRASS[0]); r(7, 7, 8, 11, STEEL[1]); r(3, 11, 12, 12, RED[2]); r(3, 11, 12, 11, RED[3]); r(3, 12, 4, 12, RED[0]); r(11, 12, 12, 12, RED[0])
FIRE, BLUE, BLACK = ([(120, 30, 14), (206, 70, 24), (246, 132, 40), (255, 206, 96)], [(20, 60, 110), (40, 130, 210), (96, 200, 255), (206, 246, 255)], [(20, 22, 26), (52, 56, 66), (90, 96, 110), (150, 158, 172)])
def ammo_rocket(r, d):
    r(3, 7, 11, 9, (118, 128, 82)); r(3, 7, 11, 7, (156, 168, 112)); r(12, 7, 13, 9, RED[2]); r(14, 8, 14, 8, RED[3]); r(1, 5, 3, 6, DARK[2]); r(1, 10, 3, 11, DARK[2]); r(1, 7, 2, 9, DARK[1]); r(8, 7, 8, 9, DARK[2])
def ammo_flame(r, d):
    r(4, 4, 11, 13, RED[2]); r(4, 4, 5, 13, RED[3]); r(11, 4, 11, 13, RED[0]); r(6, 2, 9, 3, STEEL[2]); r(4, 7, 11, 7, STEEL[1]); r(7, 9, 9, 12, FIRE[2]); r(8, 8, 8, 12, FIRE[3]); r(7, 12, 9, 12, FIRE[1])
def ammo_slug(r, d):
    for x in (2, 7, 12): r(x, 5, x + 2, 13, STEEL[1]); r(x, 5, x, 13, STEEL[3]); r(x, 3, x + 2, 4, BLUE[2]); r(x + 1, 2, x + 1, 2, BLUE[3]); r(x, 9, x + 2, 9, BLUE[1])
ART = dict(meat_scraps=meat_scraps, ammo_rocket=ammo_rocket, ammo_flame=ammo_flame, ammo_slug=ammo_slug, rc_car=rc_car, drone=drone, zip_line=zip_line, raw_titanium=raw_titanium, titanium=titanium, uranium=uranium, uranium_rod=uranium_rod, rifled_barrel=rifled_barrel, bolt=bolt, gearbox=gearbox, suspension=suspension, v8=v8, turbine=turbine, landing_gear=landing_gear, control_panel=control_panel, motor=motor, transformer=transformer, plastic=plastic, painkillers=painkillers, adrenaline=adrenaline, pipe_bomb=pipe_bomb, molotov=molotov, grenade=grenade, ammo_fire=rounds((2, 7, 12), 6, 2, FIRE), ammo_shock=rounds((2, 7, 12), 6, 2, BLUE), ammo_ap=rounds((2, 7, 12), 6, 2, BLACK), **{k: worn(d["set"], d["piece"]) for k, d in gear.PIECES.items()}, metal_dust=metal_dust, spiked_ram=spiked_ram, armor_plates=armor_plates, nitro=nitro, roof_gun=roof_gun, old_tire=old_tire, rubber=rubber, silicon_mix=silicon_mix, silicon=silicon, acid=acid, copper_wire=copper_wire, circuit=circuit, cable=cable, scrap=scrap, scrap_bundle=scrap_bundle, steel_blend=steel_blend, steel=steel, fat=fat, empty_can=can(GREEN, None), crude_oil=can(DARK, (DARK[3], (12, 12, 16))), fuel_can=can(RED, (BRASS[1], BRASS[3])),
    barrel=barrel, receiver=receiver, trigger=trigger, stock=stock, magazine=magazine, lens=lens, ammo_pistol=rounds((2, 7, 12), 8, 2, RUST), ammo_magnum=rounds((3, 9), 8, 4, STEEL), ammo_shell=shell,
    ammo_rifle=rounds((2, 7, 12), 5, 2, RUST), engine=engine, wheel=wheel, battery=battery, chassis=chassis, wing=wing, propeller=propeller, rotor=rotor, repair_kit=repair_kit, bandage=bandage, medkit=medkit)
def soul(r, d):
    d.ellipse((3, 3, 12, 12), (96, 206, 214, 255)); d.polygon([(3, 8), (12, 8), (13, 14), (10, 11), (8, 14), (6, 11), (3, 14)], fill=(96, 206, 214, 255)); d.ellipse((4, 4, 9, 9), (176, 244, 246, 255)); r(5, 7, 6, 9, (18, 52, 62)); r(9, 7, 10, 9, (18, 52, 62)); r(7, 10, 8, 11, (18, 52, 62)); r(4, 13, 4, 14, (54, 150, 166)); r(12, 13, 12, 14, (54, 150, 166)); r(9, 1, 10, 2, (176, 244, 246)); r(2, 3, 2, 4, (96, 206, 214))
def dead_heart(r, d):
    d.ellipse((2, 3, 8, 9), (92, 22, 30, 255)); d.ellipse((7, 3, 13, 9), (92, 22, 30, 255)); d.polygon([(2, 7), (13, 7), (8, 14), (7, 14)], fill=(92, 22, 30, 255)); d.ellipse((3, 4, 6, 7), (150, 40, 48, 255)); r(6, 1, 7, 4, (60, 14, 22)); r(9, 1, 10, 3, (60, 14, 22))
    for x, y in ((5, 9), (6, 10), (7, 9), (8, 8), (9, 9), (9, 11), (7, 12), (11, 7)): r(x, y, x, y, (96, 230, 214))
import gunwall_art
ART.update(gun_wall=gunwall_art.icon, rope=rope, soul=soul, dead_heart=dead_heart)
assert {*ART, *guns.SCOPES, *guns.PARTS} == set(ITEMS)
def items(): return {**{k: item(f) for k, f in ART.items()}, **{k: guns.side(guns.scope_shape(k, 0, 0)) for k in guns.SCOPES}, **{k: guns.side(guns.part_shape(k, 0, 0)) for k in guns.PARTS}}

def bench():
    import benches
    return {**gun_bench(), **{a: b for k in benches.PARTS for a, b in benches.textures(k).items()}}
def gun_bench():
    rnd = random.Random(7); out = {}
    def base(cols):
        im = Image.new("RGBA", (16, 16)); p = im.load()
        for x in range(16):
            for y in range(16): p[x, y] = tuple(max(0, min(255, c + rnd.randint(-6, 6))) for c in cols[1]) + (255,)
        return im, ImageDraw.Draw(im)
    def R(d, x0, y0, x1, y1, c): d.rectangle((x0, y0, x1, y1), c + (255,))
    im, d = base(STEEL); R(d, 0, 0, 15, 0, STEEL[3]); R(d, 0, 15, 15, 15, STEEL[0]); R(d, 2, 3, 13, 12, GREEN[1])       # top: steel with a cutting mat
    for i in range(4, 13, 3): R(d, i, 3, i, 12, GREEN[2])
    for i in range(5, 12, 3): R(d, 2, i, 13, i, GREEN[2])
    out["top"] = im
    for n in ("side", "front"):
        im, d = base(WOOD)
        for y in (6, 10): R(d, 0, y, 15, y, WOOD[0])
        R(d, 0, 0, 15, 2, STEEL[1]); R(d, 0, 0, 15, 0, STEEL[3]); R(d, 0, 3, 15, 3, WOOD[0]); R(d, 0, 3, 1, 15, STEEL[0]); R(d, 14, 3, 15, 15, STEEL[0]); R(d, 0, 14, 15, 15, STEEL[0])
        for x, y in ((0, 1), (15, 1), (0, 14), (15, 14)): R(d, x, y, x, y, STEEL[3])
        if n == "front":
            for y in (4, 9): R(d, 3, y, 12, y + 4, WOOD[2]); R(d, 3, y, 12, y, WOOD[3]); R(d, 3, y + 4, 12, y + 4, WOOD[0]); R(d, 6, y + 2, 9, y + 2, BRASS[2])
        else: d.line((4, 12, 11, 5), STEEL[2] + (255,)); R(d, 10, 4, 12, 6, STEEL[3])
        out[n] = im
    im, d = base(DARK); R(d, 0, 0, 15, 1, DARK[3]); out["metal"] = im
    im, d = base(BRASS); out["brass"] = im
    return {"gun_bench_" + k: v for k, v in out.items()}
# bench shape, shared by both editions: (from, to, texture). The big cube has its own faces.
BENCH_PARTS = [((3, 16, 6), (11, 17.5, 8), "metal"), ((3, 16, 8), (5, 17.2, 11), "metal"), ((12, 16, 3), (14, 19, 5), "metal"), ((12, 16, 11), (13, 18, 12), "brass"), ((10, 16, 11), (11, 18, 12), "brass"), ((8, 16, 11), (9, 18, 12), "brass")]

def bench_shape(k):
    """(its parts, the pictures it uses)"""
    import benches
    p = BENCH_PARTS if k == "gun_bench" else benches.PARTS[k]
    return p, ["top", "side", "front", *dict.fromkeys(["metal"] + [q[2] for q in p])]

def icon():
    im = Image.new("RGBA", (16, 16), (112, 84, 60, 255)); d = ImageDraw.Draw(im); R = lambda a, b, c, e, f: d.rectangle((a, b, c, e), f + (255,))
    for y in range(9): R(0, y, 15, y, (176 - y * 7, 116 - y * 4, 70 - y))
    R(1, 4, 4, 11, DARK[1]); R(6, 2, 9, 11, DARK[0]); R(11, 6, 14, 11, DARK[1]); R(9, 2, 9, 3, (150, 100, 62)); R(0, 12, 15, 15, (72, 62, 54)); R(0, 13, 15, 13, DARK[2])
    for x in (1, 6, 11): R(x, 13, x + 2, 13, BRASS[2])
    for x, y in ((2, 6), (7, 4), (8, 7), (12, 8)): R(x, y, x, y, BRASS[3])
    return im.resize((128, 128), Image.NEAREST)
def sheet(path):
    a = {**items(), **bench()}; W = 8; s = Image.new("RGBA", (W * 104, (len(a) + W - 1) // W * 104), (139, 139, 139, 255))
    for i, im in enumerate(a.values()): b = im.convert("RGBA").resize((96, 96), Image.NEAREST); s.paste(b, (i % W * 104 + 4, i // W * 104 + 4), b)
    s.save(path)
if __name__ == "__main__":
    import sys; sheet(sys.argv[1])
