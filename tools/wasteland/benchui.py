"""The screens of the benches where things are put together: which slots there are, what fits in them and how it looks. Shared by both editions."""
from PIL import Image, ImageDraw
from data import TABS, BENCHES, Grid, name
import guns

W, H = 176, 72                       # the picture behind the slots, in pixels
RESULT, BOOK = (8, 1), (8, 2)        # squares are (column, row), 9 by 3 like in a barrel
# bench -> slot: label, square, what fits in it. Every ingredient has one slot of its own
SLOTS = {
    "gun_bench": {
        "barrel": ("Barrel", (0, 1), ["barrel", "rifled_barrel"]), "bolt": ("Bolt", (2, 0), ["bolt"]), "receiver": ("Receiver", (2, 1), ["receiver"]), "magazine": ("Magazine", (2, 2), ["magazine"]),
        "trigger": ("Trigger", (4, 2), ["trigger"]), "stock": ("Stock", (5, 1), ["stock"]), "extra": ("Frame", (4, 0), ["steel", "scrap"])},
    "garage_bench": {
        "engine": ("Engine", (1, 1), ["engine", "v8"]), "gearbox": ("Gearbox", (2, 1), ["gearbox"]), "chassis": ("Chassis", (3, 1), ["chassis"]), "battery": ("Battery", (4, 1), ["battery"]),
        "wheels": ("Wheels", (1, 0), ["wheel"]), "suspension": ("Suspension", (1, 2), ["suspension"]), "body": ("Body", (3, 0), ["steel"]),
        "extra": ("Fitting", (5, 0), ["scrap", "glass", "armor_plates", "rubber", "acid", "turret"]), "extra2": ("Fitting", (5, 2), ["gunpowder", "circuit", "titanium"])},
    "air_bench": {
        "blades": ("Propeller or Rotor", (0, 1), ["propeller", "rotor"]), "engine": ("Engine", (1, 1), ["engine", "turbine"]), "controls": ("Controls", (2, 1), ["control_panel"]), "frame": ("Frame", (3, 1), ["chassis"]),
        "wings": ("Wings", (3, 0), ["wing"]), "gear": ("Landing Gear", (3, 2), ["landing_gear"]), "battery": ("Battery", (4, 1), ["battery"]), "body": ("Body", (5, 0), ["steel"]), "extra": ("Armor", (5, 2), ["titanium"])},
    "elec_bench": {
        "casing": ("Casing", (1, 1), ["steel", "plastic", "sorter"]), "wires": ("Wires", (3, 0), ["copper_wire"]), "circuit": ("Circuit", (3, 1), ["circuit", "control_panel"]), "power": ("Power", (3, 2), ["battery", "transformer"]),
        "motor": ("Motor", (5, 1), ["motor", "engine"]), "extra": ("Material", (1, 0), ["glass", "rubber", "redstone", "scrap", "titanium", "stick", "acid", "gunpowder", "medkit"]), "extra2": ("Extra", (5, 2), ["wheel", "lens", "rope", "silicon"])},
    "attach_bench": {
        "gun": ("Your Gun", (3, 1), []), "scope": ("Scope", (3, 0), [*guns.SCOPES]), "mz": ("Muzzle", (1, 1), []), "rail": ("Under the barrel", (2, 2), []), "mg": ("Magazine", (3, 2), []), "tr": ("Trigger", (4, 2), []), "ch": ("Charm", (5, 1), [])},
}
for _k, _p in guns.PARTS.items(): SLOTS["attach_bench"][guns.SLOTS[_p["slot"]]][2].append(_k)
BUILD = [b for b in SLOTS if b != "attach_bench"]                                   # the benches that make things
def slot_of(bench, item): return next(s for s, (_, _, a) in SLOTS[bench].items() if item in a)
# bench -> [(recipe index, result, amount, {slot: (item, how many)})]
MAKES = {b: [] for b in BUILD}
_i = 0
for _t, _, _rs in TABS:
    for _r, _n, _c in _rs:
        for _b in BUILD:
            if _t in BENCHES[_b]["tabs"]:
                _p = {slot_of(_b, k): (k, x) for k, x in _c.items()}
                assert len(_p) == len(_c), f"{_r}: two of its parts want the same slot"
                MAKES[_b].append((_i, _r, _n, {s: _p[s] for s in SLOTS[_b] if s in _p}))
        _i += 1
for _b, _m in MAKES.items():
    _sig = [tuple(sorted((s, k) for s, (k, _) in p.items())) for _, _, _, p in _m]; assert len(set(_sig)) == len(_sig), f"{_b}: two things are made of the same parts"
    _used = {k for _, _, _, p in _m for k, _ in p.values()}; assert _used == {k for _, _, a in SLOTS[_b].values() for k in a}, (_b, _used ^ {k for _, _, a in SLOTS[_b].values() for k in a})
for _b, _s in SLOTS.items(): assert len({q for _, q, _ in _s.values()} | {RESULT, BOOK}) == len(_s) + 2, _b
def cell(q): return q[1] * 9 + q[0]                                                # square -> slot number in the barrel
def xy(q): return 8 + 18 * q[0], 18 + 18 * q[1]                                    # square -> its pixels

# ---------------------------------------------------------------- the pictures: a drawing on the bench, with the slots on top
PAPER = {"gun_bench": ((58, 48, 38), (72, 60, 46), (150, 122, 82)), "attach_bench": ((48, 40, 64), (60, 50, 80), (136, 116, 172)), "garage_bench": ((34, 50, 58), (43, 62, 72), (104, 146, 164)),
         "air_bench": ((34, 46, 74), (43, 57, 90), (112, 140, 196)), "elec_bench": ((28, 56, 42), (36, 70, 52), (190, 128, 70))}
def drawing(d, k, c, ink):
    """The outline of what is being built, on the 9 by 3 squares."""
    L = lambda *p, w=1: d.line(p, ink, w); P = lambda *p: d.polygon(p, c, ink)
    if k in ("gun_bench", "attach_bench"):
        P((4, 39), (40, 39), (40, 34), (100, 34), (118, 37), (130, 37), (130, 60), (118, 60), (104, 51), (98, 51), (104, 69), (84, 69), (80, 53), (64, 53), (66, 69), (46, 69), (44, 51), (4, 47))
        L(40, 39, 40, 51); L(100, 34, 100, 51)
    elif k == "garage_bench":
        d.rounded_rectangle((12, 20, 122, 67), 9, c, ink); d.rounded_rectangle((60, 25, 104, 62), 5, None, ink)
        for x in (24, 92): d.rectangle((x, 15, x + 18, 19), ink); d.rectangle((x, 68, x + 18, 70), ink)
        L(12, 30, 60, 30); L(12, 57, 60, 57)
    elif k == "air_bench":
        P((10, 38), (24, 36), (58, 36), (56, 16), (84, 16), (84, 36), (112, 38), (112, 22), (126, 22), (128, 43), (126, 66), (112, 66), (112, 50), (84, 52), (84, 71), (56, 71), (58, 52), (24, 52), (10, 50)); L(7, 20, 7, 68, w=2)
    elif k == "elec_bench":
        d.rounded_rectangle((8, 16, 128, 70), 3, c, ink)
        for p in ((43, 44, 62, 44), (80, 44, 98, 44), (71, 34, 71, 38), (71, 50, 71, 56), (43, 26, 52, 26, 52, 44), (90, 44, 90, 62, 98, 62), (80, 26, 118, 26, 118, 36), (12, 64, 58, 64), (12, 20, 22, 20)): L(*p)
        for x, y in ((12, 64), (118, 26), (12, 20), (124, 64), (52, 44), (90, 44)): d.ellipse((x - 1, y - 1, x + 1, y + 1), ink)
def box(d, x, y, inside=(124, 124, 130), dark=(38, 38, 44), light=(214, 214, 220)):
    d.rectangle((x - 1, y - 1, x + 16, y + 16), light); d.rectangle((x - 1, y - 1, x + 15, y + 15), dark); d.rectangle((x, y, x + 15, y + 15), inside)
def faint(im, back):
    """A part as a shadow: what belongs in an empty slot."""
    im = im.convert("RGBA")
    if im.size != (16, 16): im = im.crop(im.getbbox()); im.thumbnail((15, 15), Image.LANCZOS); q = Image.new("RGBA", (16, 16)); q.paste(im, ((16 - im.width) // 2, (16 - im.height) // 2)); im = q
    out = Image.new("RGBA", (16, 16)); a, b = im.load(), out.load()
    for x in range(16):
        for y in range(16):
            r, g, bl, al = a[x, y]
            if al > 60: v = (r * 3 + g * 6 + bl) // 10; b[x, y] = tuple(int(q * .74 + v * .16) for q in back) + (255,)
    return out
def picture(k, art):
    """art: item -> its 16x16 picture."""
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); dark, mid, ink = PAPER[k]
    d.rectangle((4, 4, 171, 70), dark); d.rectangle((4, 4, 171, 70), None, (20, 20, 24))
    for x in range(8, 171, 9): d.line((x, 15, x, 69), mid)
    for y in range(17, 70, 9): d.line((5, y, 170, y), mid)
    d.rectangle((5, 5, 170, 14), mid); drawing(d, k, mid, ink)
    for s, (_, q, a) in SLOTS[k].items():
        x, y = xy(q); box(d, x, y)
        if len(a) > 4 and k != "attach_bench" or a and a[0] not in art: d.rectangle((x + 7, y + 4, x + 8, y + 11), (92, 92, 98)); d.rectangle((x + 4, y + 7, x + 11, y + 8), (92, 92, 98))       # all kinds of things: a plus
        else: im.alpha_composite(faint(art[a[0] if a else "gun"], (124, 124, 130)), (x, y))
    if k != "attach_bench":
        x, y = xy(RESULT); d.rectangle((x - 4, y - 4, x + 19, y + 19), ink); box(d, x, y, (150, 146, 128)); x, y = xy((6, 1)); d.rectangle((x + 4, y + 5, x + 17, y + 10), ink)
        for i in range(8): d.line((x + 18 + i, y + i, x + 18 + i, y + 15 - i), ink)
        x, y = xy(BOOK); box(d, x, y)
    return im
# ---- a phone has less room to the side but wants bigger squares: 26 pixels, and the result in a row of its own at the bottom ----
TOUCH = (160, 112)
def touch_xy(k, q): c, r = {RESULT: (5, 3), BOOK: (0, 3)}.get(q, q) if k != "attach_bench" else q; return 2 + 26 * c, 3 + 26 * r + (2 if r == 3 else 12 if k == "attach_bench" else 0)
def touch(k, art):
    dark, mid, ink = PAPER[k]; im = Image.new("RGBA", TOUCH, dark + (255,)); d = ImageDraw.Draw(im)
    for x in range(2, 160, 13): d.line((x, 0, x, 111), mid)
    for y in range(3, 112, 13): d.line((0, y, 159, y), mid)
    line = Image.new("RGBA", (W, H)); drawing(ImageDraw.Draw(line), k, mid, ink); line = line.crop((7, 15, 7 + 110, 72)).resize((round(110 * 26 / 18), round(57 * 26 / 18)), Image.NEAREST); im.alpha_composite(line, (1, 12 if k == "attach_bench" else 0))
    if k != "attach_bench": d.rectangle((0, 82, 159, 111), dark); d.line((0, 82, 159, 82), ink)
    d.rectangle((0, 0, 159, 111), None, (20, 20, 24))
    def slot(x, y, inside, hint=None, plus=False):
        d.rectangle((x, y, x + 25, y + 25), (214, 214, 220)); d.rectangle((x, y, x + 24, y + 24), (38, 38, 44)); d.rectangle((x + 1, y + 1, x + 24, y + 24), inside)
        if plus: d.rectangle((x + 12, y + 7, x + 13, y + 18), (92, 92, 98)); d.rectangle((x + 7, y + 12, x + 18, y + 13), (92, 92, 98))
        elif hint: im.alpha_composite(faint(hint, inside).resize((24, 24), Image.NEAREST), (x + 1, y + 1))
    for s, (_, q, a) in SLOTS[k].items(): slot(*touch_xy(k, q), (124, 124, 130), art.get(a[0] if a else "gun"), plus=len(a) > 4 and k != "attach_bench" or bool(a) and a[0] not in art)
    if k != "attach_bench":
        x, y = touch_xy(k, RESULT); d.rectangle((x - 2, y - 2, 159, y + 25), ink); slot(x, y, (150, 146, 128)); slot(*touch_xy(k, BOOK), (124, 124, 130))
        d.rectangle((92, y + 10, 108, y + 15), ink)
        for i in range(8): d.line((109 + i, y + 5 + i, 109 + i, y + 20 - i), ink)
    return im
def icons():
    """The recipe book in the corner, and the sign that something is missing."""
    out = {}
    for k in ("ui_book", "ui_more"):
        im = Image.new("RGBA", (16, 16)); d = ImageDraw.Draw(im); R = lambda x0, y0, x1, y1, c: d.rectangle((x0, y0, x1, y1), c + (255,)); out[k] = im
        if k == "ui_book":
            R(2, 2, 13, 14, (74, 34, 26)); R(3, 2, 13, 12, (150, 60, 44)); R(3, 2, 4, 12, (196, 92, 66)); R(4, 13, 13, 13, (236, 226, 200)); R(6, 4, 11, 8, (226, 182, 82)); R(7, 5, 10, 5, (120, 80, 30)); R(7, 7, 10, 7, (120, 80, 30))
        else:
            d.ellipse((1, 1, 14, 14), (70, 20, 18, 255)); d.ellipse((2, 2, 13, 13), (190, 52, 42, 255)); R(7, 4, 8, 8, (255, 236, 224)); R(7, 10, 8, 11, (255, 236, 224))
    return out
if __name__ == "__main__":
    for b, m in MAKES.items():
        for i, r, n, p in m: print(b, i, name(r), n, p)
