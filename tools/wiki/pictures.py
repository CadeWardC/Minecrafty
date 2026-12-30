"""Pictures for the wiki: ruins from their blocks, guns from their shapes, item icons, and the models drawn by render.js. Run: python tools/wiki/pictures.py"""
import os, sys, random, shutil
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "../.."); sys.path.insert(0, os.path.join(R, "tools/wasteland"))
import world as W, guns as G
OUT = os.path.join(R, "docs/wiki/img"); os.makedirs(OUT + "/i", exist_ok=True)
save = lambda im, n, q=86: im.save(f"{OUT}/{n}.webp", quality=q, method=6)

# ---------------------------------------------------------------- ruins
C = {**W.COLORS, "barrel": (150, 104, 56), "stone": (125, 125, 125), "cobble_slab": (127, 127, 127), "slab": (158, 158, 158), "plank_slab": (162, 130, 78), "tuff": (108, 109, 102), "orange_terracotta": (161, 83, 37), "red_terracotta": (143, 61, 46), "mossy_cobblestone": (110, 118, 94), "dark_oak_planks": (66, 43, 20), "crafting_table": (128, 90, 54), "bookshelf": (130, 96, 60),
     "sandstone": (216, 203, 155), "blackstone": (42, 36, 41), "polished_blackstone": (53, 48, 56), "white_wool": (228, 232, 234), "red_wool": (160, 39, 34), "furnace": (96, 96, 96), "cauldron": (62, 60, 62), "campfire": (92, 64, 40), "fire": (240, 140, 40), "lantern": (240, 190, 90), "water": (70, 116, 170), "gray_stained_glass": (76, 78, 82), "glass": (200, 224, 232), "dead_bush": (130, 92, 44), "short_dry_grass": (186, 160, 96), "tall_dry_grass": (186, 160, 96), "cobweb": (225, 228, 230), "redstone_lamp": (150, 92, 52)}
def color(k): return C.get(k) or ((114, 84, 48) if "spruce" in k else (150, 97, 83) if k.startswith("brick") else (122, 121, 122) if "stone_brick" in k else (112, 88, 54) if "log" in k else (162, 130, 78) if "oak" in k or "ladder" in k else (120, 120, 120))
SEE = {"glass_pane": 70, "glass": 70, "light_gray_stained_glass": 90, "gray_stained_glass": 140, "cobweb": 50, "water": 215}
LOW = {"slab": .5, "cobble_slab": .5, "plank_slab": .5, "campfire": .4, "fire": .5}; SMALL = {"iron_bars": .3, "oak_fence": .3, "lantern": .4, "dead_bush": .4, "short_dry_grass": .3, "tall_dry_grass": .3}
def ruin(pieces, s=10, deep=0, turn=0, cut=99):
    """pieces: [(piece, x, z)]. Drawn from the south-east, with s pixels to half a block and light from the left."""
    b = {}
    for p, ox, oz in pieces:
        ox -= min(q[0] for q in p.b); oz -= min(q[2] for q in p.b)
        for (x, y, z), k in p.b.items():
            if k != "air" and -deep <= y < cut: b[x + ox, y, z + oz] = k
    X, Z = max(q[0] for q in b) + 1, max(q[2] for q in b) + 1
    for _ in range(turn): b = {(z, y, X - 1 - x): k for (x, y, z), k in b.items()}; X, Z = Z, X
    lo, Y = min(q[1] for q in b), max(q[1] for q in b) + 1; im = Image.new("RGBA", ((X + Z) * s + 4, (X + Z) * s // 2 + (Y - lo) * s * 6 // 5 + 8)); d = ImageDraw.Draw(im); h = s * 1.2; r = random.Random(4); solid = lambda q: W.full(b.get(q)) and b[q] not in SEE
    for (x, y, z), k in sorted(b.items(), key=lambda q: (q[0][0] + q[0][2], q[0][1])):
        if solid((x + 1, y, z)) and solid((x, y + 1, z)) and solid((x, y, z + 1)): continue
        a = SEE.get(k, 255); m = 1 + r.uniform(-.07, .07); c = [q * m for q in color(k)]; w = SMALL.get(k, 1); t = LOW.get(k, .6 if "stairs" in k else 1)
        # the side a stack of blocks throws its shadow on, and corners get darker towards other blocks
        lit = 1 if not any(solid((x - i, y + i, z)) for i in range(1, 7)) else .74
        u, v = (x - z + Z) * s + 2, (x + z) * s / 2 + (Y - y - 1) * h + 4 + h * (1 - t) + s / 2 * (1 - w); W_, Q = s * w, s * w / 2; T = h * t; f = lambda g: tuple(max(0, min(255, int(q * g * e))) for q, e in zip(c, (1.05, 1, .93))) + (a,)
        g = Image.new("RGBA", (int(2 * s) + 4, int(s + h) + 4)) if a < 255 else None; D, o, i = (ImageDraw.Draw(g), int(u - s) - 1, int(v) - 1) if g else (d, 0, 0); P = lambda *q: [(e - o, n - i) for e, n in q]
        if not solid((x, y, z + 1)): D.polygon(P((u - W_, v + Q), (u, v + 2 * Q), (u, v + 2 * Q + T), (u - W_, v + Q + T)), fill=f(.78))
        if not solid((x + 1, y, z)): D.polygon(P((u + W_, v + Q), (u, v + 2 * Q), (u, v + 2 * Q + T), (u + W_, v + Q + T)), fill=f(.52))
        if not solid((x, y + 1, z)): D.polygon(P((u, v), (u + W_, v + Q), (u, v + 2 * Q), (u - W_, v + Q)), fill=f(1.12 * lit))
        if g: im.alpha_composite(g, (max(0, o), max(0, i)))
    return im.crop(im.getbbox())
def fit(im, w=1100, h=820): im = im.copy(); im.thumbnail((w, h), Image.LANCZOS); return im
def ruins():
    piece = lambda pool, n: W.POOLS[pool][n][1]()
    city = [("lots_d", "highrise_2"), ("lots_d", "highrise_3"), ("lots_d", "offices_2"), ("lots_d", "hospital"), None, ("lots_d", "offices_1"), ("lots_d", "highrise_1"), ("lots_d", "police"), ("lots_m", "store_1")]
    town = [("lots_m", "church"), ("lots_s", "house_1"), ("lots_s", "trailers_1"), ("lots_s", "house_2"), ("town_center", "town_plaza"), ("lots_s", "small_house_1"), ("lots_s", "garage_2"), ("lots_s", "house_3"), ("lots_m", "store_1")]
    def block(names, gap=3):
        ps = [piece(*n) if n else piece("center", "plaza_1") for n in names]; size = lambda p, i: max(q[i] for q in p.b) - min(q[i] for q in p.b) + 1; cols = [max(size(ps[r * 3 + c], 0) for r in range(3)) for c in range(3)]; rows = [max(size(ps[r * 3 + c], 2) for c in range(3)) for r in range(3)]; ground = W.Piece(1); w, l = sum(cols) + 4 * gap, sum(rows) + 4 * gap
        for x in range(w):
            for z in range(l): ground.set(x, 0, z, ground.r.choice(("gray_concrete",) * 5 + ("cobbled_deepslate", "gravel")))
        out = [(ground, 0, 0)]
        for i, p in enumerate(ps): r, c = divmod(i, 3); out.append((p, gap + sum(cols[:c]) + c * gap + (cols[c] - size(p, 0)) // 2, gap + sum(rows[:r]) + r * gap + (rows[r] - size(p, 2)) // 2))
        return out
    save(fit(ruin(block(city[::-1]), 6, turn=2), 1400, 1100), "city"); save(fit(ruin(block(town), 7), 1400, 1000), "town")
    for t in ("burned", "overgrown", "military"):
        d, m = list(W.POOLS["lots_d_" + t]), list(W.POOLS["lots_m_" + t]); names = [("lots_d_" + t, d[i % len(d)]) for i in range(5)] + [("lots_m_" + t, m[i % len(m)]) for i in range(3)]; names.insert(4, None); ps = block(names[::-1])
        save(fit(ruin(ps, 6, turn=2), 1300, 1000), "city_" + t)
    save(fit(ruin([(piece("crash", "crash_1"), 0, 0)], 11), 1000, 900), "crash"); save(fit(ruin([(piece("reactor", "reactor"), 0, 0)], 9), 1000, 900), "reactor_ruin")
    a = piece("airfield", "airfield_1"); save(fit(ruin([(a, 0, 0)], 8), 1300, 900), "airfield")
    for n, pool, k, deep, turn in (("farm", "farm", "farm_1", 0, 0), ("gas_station", "gas_station", "gas_station_1", 0, 0), ("oil_rig", "oil_rig", "oil_rig", 0, 0), ("bandit_camp", "bandit_camp", "bandit_camp_1", 0, 0), ("radio_tower", "radio_tower", "radio_tower", 0, 0), ("camp", "camp", "camp_1", 0, 0), ("safe_zone", "camp", "haven", 0, 0)): save(fit(ruin([(piece(pool, k), 0, 0)], 12, deep, turn), 1000, 900), n)
    save(fit(ruin([(piece("zombie_tower", "zombie_tower"), 0, 0)], 8), 800, 1100), "zombie_tower")
    save(fit(ruin([(piece("bunker", "bunker_1"), 0, 0)], 12, cut=4), 1000, 900), "bunker")      # without its roof
# ---------------------------------------------------------------- guns, from the side
def gun(g, s=22):
    b = G.SHAPES[g]; z0, z1, y0, y1 = min(q[0] for q in b), max(q[2] for q in b), min(q[1] for q in b), max(q[3] for q in b); im = Image.new("RGBA", (int((z1 - z0) * s) + 2, int((y1 - y0) * s) + 2)); d = ImageDraw.Draw(im)
    for a, lo, c, hi, w, k in sorted((q[:6] for q in b), key=lambda q: q[4]):
        x, y, X, Y = (a - z0) * s, (y1 - hi) * s, (c - z0) * s, (y1 - lo) * s; col = G.PAL[k]; m = lambda g: tuple(max(0, min(255, int(q * g))) for q in col) + (255,); e = min(s * .22, (Y - y) / 3)
        d.rectangle((x, y, X, Y), fill=m(1)); d.rectangle((x, y, X, y + e), fill=m(1.3)); d.rectangle((x, Y - e, X, Y), fill=m(.72))
    return im
# ---------------------------------------------------------------- the game's own ingredients, in our own drawings
ART = {
 "raw_copper": ("k#7a4432 g#c06a48 w#e8a07a b#5f9b83", "........|..gww...|.gwggbk.|.gggbkk.|gwgkggbk|gbggwggk|.kbgggk.|..kkkk.."), "bone": ("k#a9a48e g#dedac6 w#f8f6ea", ".....ww.|.....wgw|....wggk|...wgk..|..wgk...|wwgk....|wggk....|.gk....."),
 "gravel": ("k#6e6866 g#8f8986 w#b1aba7 b#5a5553", "gwgkkgwg|kggwbggk|gbggwwgg|wwgkggbg|gggwwkgg|kbggwgkw|gwwgbggg|ggkgggwk"),
 "sand": ("k#c9b98a g#dccb9c w#efe2ba", "wgwwgkwg|gwgkwgww|wgggwwgk|gkwgwgwg|wwgwkggw|gwkggwwg|kggwwgkw|wgwgkwgg"),
 "coal": ("k#222428 g#3c4046 w#5d636b", "..gkk...|.gwkgk..|.gkkkkk.|kkgkkgkk|kwkkkkkk|.kkgkkk.|..kkkk..|........"), "gunpowder": ("k#4c4c50 g#77777c w#a2a2a6", "........|...w....|..wgg...|.g.gkw..|.gwgggk.|wggkgggg|.kggggk.|........"),
 "bone_meal": ("k#b9b9a6 g#dcdccb w#f6f6ea", "........|...w....|..wgg...|.gwggw..|.gwgggk.|wggkgwgg|.kggggk.|........"), "flint": ("k#26272b g#4a4c54 w#777a85", "...gk...|..gwkk..|..gwkk..|.gwgkkk.|.gwgkkk.|.ggkkkk.|..kkkk..|...kk..."),
 "paper": ("k#b8bcc2 g#d9dce0 w#f6f8fa", ".wwwwwg.|.wkkkwg.|.wwwwwg.|.wkkkwg.|.wwwwwg.|.wkkwwg.|.wwwwwg.|.gggggg."), "copper": ("k#8c4a32 g#c8704e w#f0a37e", "........|...wwww.|..wgggk.|.wgggkk.|wgggkkk.|ggggkk..|kkkkk...|........"), "iron": ("k#8b8b8b g#c9c9c9 w#f5f5f5", "........|...wwww.|..wgggk.|.wgggkk.|wgggkkk.|ggggkk..|kkkkk...|........"), "gold": ("k#b3741b g#f2bd2e w#fff08a", "........|...wwww.|..wgggk.|.wgggkk.|wgggkkk.|ggggkk..|kkkkk...|........"),
 "redstone": ("k#6d0f0b g#b51a12 w#ff4a38", "........|...w....|..ggk...|.gwgkg..|.ggggwk.|kgwkgggg|.kggkgk.|........"), "stick": ("k#4b3318 g#7d5a30 w#a57c48", "......wk|.....wgk|....wgk.|...wgk..|..wgk...|.wgk....|wgk.....|kk......"), "leather": ("k#7a3f1f g#a8592e w#cf7a47", ".w....w.|.ggwwgg.|..gggg..|..gggk..|..gggk..|.gggggk.|.gk..gk.|........"),
 "glass": ("k#9fc4d0 g#d3eaf0 w#ffffff", "kkkkkkkk|kgggwggk|kggwgggk|kgwggggk|kwggggwk|kggggwgk|kgggwggk|kkkkkkkk"), "bucket": ("k#6e6e6e g#a9a9a9 w#e4e4e4", "........|.wwwwww.|wkkkkkkg|.wggggk.|.wggggk.|..wggk..|..wggk..|...gg..."), "water_bucket": ("k#6e6e6e g#a9a9a9 w#e4e4e4 b#3b7fd0", "........|.wwwwww.|wbbbbbbg|.wggggk.|.wggggk.|..wggk..|..wggk..|...gg..."), "minecart": ("k#4d4d52 g#85858c w#bdbdc4", "........|w......w|wk....kg|wkkkkkkg|wggggggk|.gggggk.|.k....k.|........"),
 "iron_door": ("k#8b8b8b g#c4c4c4 w#efefef", ".wwwww..|.wk.kg..|.wk.kg..|.wgggg..|.wgggk..|.wgggg..|.wgggg..|.ggggk.."), "rail": ("k#6b4a26 g#a9a9a9 w#e0e0e0", ".g....g.|kgkkkkgk|.w....w.|kgkkkkgk|.g....g.|kwkkkkwk|.g....g.|kgkkkkgk"), "raw_iron": ("k#8a6a52 g#c49a7a w#ecd0b8", "........|..wgg...|.wggwgk.|.ggkgggk|wgggggkk|gkgwggk.|.kggkk..|........"), "string": ("k#b0b0b0 g#dddddd w#ffffff", "......w.|....ww..|...w..g.|..w...g.|...ww.g.|.....w..|..www...|.w......"),
 "planks": ("k#7e6237 g#a88754 w#c29d62", "wwwwwwww|gggkgggg|kkkkkkkk|wwwwwkww|gggggggg|kkkkkkkk|wwkwwwww|gggggggg"), "crafting_table": ("k#5a3d1e g#9c7443 w#caa066", "wwwwwwww|wkwkkwkw|kkkkkkkk|gkggggkg|gkgkkgkg|ggkggkgg|gkggggkg|kkkkkkkk"), "rotten_flesh": ("k#6b3a22 g#a5532f w#8c8a3a", "..gg....|.gggkg..|.gwggkg.|..ggggk.|.kggwgg.|..kgggk.|...kgg..|........"), "bread": ("k#7d5520 g#b5822f w#dcae5c", "........|....wwg.|..wwggk.|.wggkgk.|wgkggk..|ggggk...|.kkk....|........"),
 "steak": ("k#4a2a18 g#7d4a2c w#a9714a", "........|..wwww..|.wggggk.|wggwgggk|wgggggwk|.gwgggk.|..kkkk..|........"), "porkchop": ("k#a34a4a g#e58a86 w#f6bdb4 b#f3e3d2", "........|..bbbb..|.bgwwgk.|bgwggggk|bggggwgk|.bggggk.|..kkkk..|........"), "golden_apple": ("k#b3741b g#f2bd2e w#fff08a b#5e4020", "....b...|...b....|.wggggg.|wwggggkg|wggggggk|gggggggk|.ggggkk.|..gkgk.."), "sapling": ("k#2f5a1c g#4e8b2f w#79b24d b#5e4020", "..wgg...|.wgggkg.|.ggkgggk|..gwggk.|...bgk..|...b....|..bb....|........"), "torch": ("k#4b3318 g#7d5a30 w#ffd65c b#fff6c0", "........|...bw...|...ww...|...gk...|...gk...|...gk...|...gk...|........"),
 "diamond": ("k#1b8c86 g#4adfd2 w#c9fff8", "........|..wwgg..|.wwgggk.|wwgggggk|.gggggk.|..gggk..|...gk...|........"), "emerald": ("k#0f7a32 g#2bd062 w#9bffbd", "...wg...|..wggk..|.wgwggk.|.wggggk.|.wggggk.|.wggggk.|..ggkk..|...kk..."), "furnace": ("k#3d3d3d g#7a7a7a w#a3a3a3 b#f0912c", "wwwwwwww|wggggggk|wgkkkkgk|wgkkkkgk|wggggggk|wgkbbkgk|wgbbbbgk|kkkkkkkk"), "inventory": ("k#5a4227 g#8f7350 w#c4a678", "kkkkkkkk|kggkkggk|kgwkkgwk|kkkkkkkk|kkkkkkkk|kggkkggk|kgwkkgwk|kkkkkkkk"),
 "chest": ("k#3a2614 b#8a5a2c l#b07a40 g#d8c070", "kkkkkkkk|kllllllk|kbbbbbbk|kkkggkkk|kbbggbbk|kbbbbbbk|kbbbbbbk|kkkkkkkk"),
 "gun_bench": ("k#3b3f47 g#7e8796 w#cea042 b#76502e", "wwwwwwww|kgkkkggk|kkkkkkkk|bbbbbbbb|bkkbbggb|bkkbbbbb|bbbbbbbb|kb....bk")}
def icons():
    for f in os.listdir(f"{R}/Wasteland_Addon/Wasteland_RP/textures/items/wl"):
        if not any(x in f for x in (*(f"_{q}" for q in G.SCOPES), "_silencer", "_flashlight", "_laser", "_launcher", *(f"_{q}" for q in G.PARTS))): shutil.copy(f"{R}/Wasteland_Addon/Wasteland_RP/textures/items/wl/{f}", f"{OUT}/i/{f}")
    import benches
    for k in benches.BENCHES: shutil.copy(f"{R}/Wasteland_ResourcePack/assets/wl/textures/block/{k}_front.png", f"{OUT}/i/{k}.png")
    for k, (pal, rows) in ART.items():
        pal = {q[0]: tuple(int(q[i:i + 2], 16) for i in (2, 4, 6)) + (255,) for q in pal.split()}; im = Image.new("RGBA", (8, 8)); [im.putpixel((x, y), pal[c]) for y, r in enumerate(rows.split("|")) for x, c in enumerate(r) if c != "."]; im.save(f"{OUT}/i/{k}.png")
    shutil.copy(f"{OUT}/i/gun_wall.png", f"{OUT}/i/gun_bench.png")
def upgrades():
    import cars as V, numpy as np; a = np.asarray(V.view("truck", 38, 20, 7, more=True)).copy(); a[(a[..., :3] == (196, 184, 160)).all(-1)] = 0; im = Image.fromarray(a); save(im.crop(im.getbbox()), "upgrades")
def models():
    d = os.environ.get("RENDERS", H + "/out")
    if not os.path.isdir(d): return print("no pictures from render.js, keeping the old ones")
    for f in sorted(os.listdir(d)):
        if f.endswith(".png"): im = Image.open(f"{d}/{f}"); save(fit(im.crop(im.getbbox()), 900, 760), f[:-4])
if __name__ == "__main__": icons(); upgrades(); models(); ruins(); [save(fit(gun(g), 900, 400), "gun_" + g) for g in G.GUNS]; print(len(os.listdir(OUT)), "pictures,", sum(os.path.getsize(os.path.join(a, f)) for a, _, fs in os.walk(OUT) for f in fs) // 1024, "KB")
