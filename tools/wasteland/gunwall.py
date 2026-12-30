"""The Gunsmithing Wall: a frame for every part of a gun, on a wall four wide and two high. It takes the place of the Gunsmithing Bench. Shared by both editions."""
from PIL import Image, ImageDraw
import benchui as U, guns
from data import ITEMS, name

B = "gun_bench"; COLS, ROWS, PX = 4, 2, 32                # PX = pixels for every block
SLOTS = U.SLOTS[B]; MAKES = U.MAKES[B]; GUNS = [r for _, r, _, _ in MAKES]
# where everything is, (column, row) from the top left. The gun comes into the last frame. While there is none, that one opens the list
CELLS = {"barrel": (0, 0), "bolt": (1, 0), "receiver": (2, 0), "stock": (3, 0), "extra": (0, 1), "magazine": (1, 1), "trigger": (2, 1), "result": (3, 1)}
assert {*CELLS} == {*SLOTS, "result"} and len({*CELLS.values()}) == len(CELLS) == COLS * ROWS
ROOM = "Needs a wall 4 blocks wide and 2 high, with nothing in front of it"
BUSY = "Something is being built here"
OLD = "The Gunsmithing Bench goes on a wall now: 4 blocks wide and 2 high"
HINT = {s: f"{label}: " + " or ".join(name(k) for k in fits) for s, (label, _, fits) in SLOTS.items()}

# ---------------------------------------------------------------- building: the parts fly together in front of the wall, a hammer comes down three times, and there is the gun
ORDER = ["receiver", "barrel", "bolt", "trigger", "magazine", "stock", "extra"]
SPOT = {"barrel": (-.5, .04), "bolt": (-.12, .16), "receiver": (0, 0), "stock": (.5, -.02), "magazine": (-.12, -.3), "trigger": (.16, -.24), "extra": (-.3, -.1)}      # (right, up) for whoever stands in front of it
assert {*ORDER} == {*SLOTS} == {*SPOT}
FIRST, EACH, FLY, HITS, GAP, TURN, HAND, OUT = 2, 6, 5, 3, 6, 16, 5, .5      # ticks: the first part, every next one, how long it flies. OUT = blocks in front of the wall
def times(parts):
    """When what happens, in ticks: the parts, the hits, the gun, its turn, off to the player, done."""
    start = [FIRST + EACH * i for i in range(len(parts))]; hits = [start[-1] + FLY + 4 + GAP * i for i in range(HITS)]; gun = hits[-1] + 3; turn = gun + 6; go = turn + TURN + 3
    return dict(parts=start, hits=hits, gun=gun, turn=turn, go=go, done=go + HAND)
def kinds(p): return {(s, k) for s, (k, _) in p.items()}
# guns that nothing else could still become: they are built as soon as the last part is in. The others wait for a tap, or were picked in the list
SURE = [r for _, r, _, p in MAKES if not any(kinds(p) < kinds(q) for _, _, _, q in MAKES)]

def board(art):
    """The whole panel: a drawing of a gun, with a frame for every part."""
    dark, mid, ink = U.PAPER[B]; im = Image.new("RGBA", (COLS * PX, ROWS * PX), dark + (255,)); d = ImageDraw.Draw(im); W, H = im.size
    for x in range(0, W, 16): d.line((x, 0, x, H), mid)
    for y in range(0, H, 16): d.line((0, y, W, y), mid)
    # muzzle on the left, like on the bench
    P = [(4, 12), (33, 12), (33, 5), (97, 5), (124, 9), (124, 29), (114, 29), (100, 23), (95, 25), (99, 58), (78, 58), (76, 30), (62, 30), (60, 60), (36, 60), (38, 25), (33, 21), (4, 21)]
    d.polygon(P, mid, ink); d.line(P + [P[0]], ink, 1); d.line((33, 12, 33, 21), ink); d.line((97, 5, 95, 25), ink)
    for s, (c, r) in CELLS.items():
        n = 24 if s == "result" else 22; x, y = c * PX + (PX - n) // 2, r * PX + (PX - n) // 2
        if s == "result": d.rectangle((x - 2, y - 2, x + n + 1, y + n + 1), ink)
        d.rectangle((x - 1, y - 1, x + n, y + n), (214, 214, 220)); d.rectangle((x - 1, y - 1, x + n - 1, y + n - 1), (38, 38, 44)); back = (150, 146, 128) if s == "result" else (124, 124, 130); d.rectangle((x, y, x + n - 1, y + n - 1), back)
        if s == "result": q = U.icons()["ui_book"]; q = q.crop(q.getbbox()).resize((9, 9), 0); im.alpha_composite(q, (x + 1, y + n - 10))
        else: im.alpha_composite(U.faint(art[SLOTS[s][2][0]], back), (x + 3, y + 3))
    for i in range(2): d.rectangle((i, i, W - 1 - i, H - 1 - i), None, ((176, 128, 44), (110, 74, 24))[i])
    for x in (3, W - 5):
        for y in (3, H - 5): d.rectangle((x, y, x + 1, y + 1), (250, 226, 142))
    return im
def cell(im, i): c, r = i % COLS, i // COLS; return im.crop((c * PX, r * PX, (c + 1) * PX, (r + 1) * PX))
def dim(im):
    """A gun that is not ready: only its shadow."""
    im = im.convert("RGBA"); r, g, b, a = im.split(); return Image.merge("RGBA", [q.point(lambda v: int(v * .3 + 18)) for q in (r, g, b)] + [a])
def hammer():
    """The hammer that comes down on it, head at the top."""
    im = Image.new("RGBA", (16, 16)); d = ImageDraw.Draw(im); R = lambda x0, y0, x1, y1, c: d.rectangle((x0, y0, x1, y1), c + (255,))
    R(7, 5, 8, 15, (138, 94, 56)); R(7, 5, 7, 15, (100, 66, 38)); R(7, 13, 8, 15, (46, 50, 58)); R(3, 1, 12, 5, (104, 116, 132)); R(3, 1, 12, 1, (205, 216, 228)); R(3, 5, 12, 5, (62, 70, 82)); R(3, 1, 4, 5, (150, 163, 180)); R(11, 1, 12, 5, (70, 76, 86))
    return im
