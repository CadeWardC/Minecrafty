"""The Gunsmithing Wall: the slots of the Gunsmithing Bench, one block each, on a wall five wide and three high. Shared by both editions."""
from PIL import Image, ImageDraw
import benchui as U, guns
from data import ITEMS, name

B = "gun_bench"; COLS, ROWS, PX = 5, 3, 32                # PX = pixels for every block
SLOTS = U.SLOTS[B]; MAKES = U.MAKES[B]; GUNS = [r for _, r, _, _ in MAKES]
# where everything is, (column, row) from the top left
CELLS = {"book": (0, 0), "bolt": (2, 0), "extra": (3, 0), "barrel": (0, 1), "receiver": (2, 1), "stock": (3, 1), "result": (4, 1), "magazine": (2, 2), "trigger": (3, 2)}
assert {*CELLS} == {*SLOTS, "book", "result"} and len({*CELLS.values()}) == len(CELLS)
NOTE = (4, 2)                                             # what is still missing stands here
ROOM = "Needs a wall 5 blocks wide and 3 high, with nothing in front of it"
HINT = {s: f"{label}: " + " or ".join(name(k) for k in fits) for s, (label, _, fits) in SLOTS.items()}

def board(art):
    """The whole panel: a drawing of a gun, with a frame for every part."""
    dark, mid, ink = U.PAPER[B]; im = Image.new("RGBA", (COLS * PX, ROWS * PX), dark + (255,)); d = ImageDraw.Draw(im); W, H = im.size
    for x in range(0, W, 16): d.line((x, 0, x, H), mid)
    for y in range(0, H, 16): d.line((0, y, W, y), mid)
    # muzzle on the left, like on the bench
    P = [(4, 43), (52, 43), (52, 36), (96, 36), (128, 38), (128, 66), (118, 66), (112, 58), (118, 90), (100, 90), (94, 60), (86, 60), (88, 92), (68, 92), (66, 58), (52, 56), (4, 54)]
    d.polygon(P, mid, ink); d.line(P + [P[0]], ink, 1); d.line((52, 43, 52, 56), ink); d.line((96, 36, 96, 60), ink)
    x, y = 4 * PX, PX + 15; d.rectangle((x - 1, y - 2, x + 4, y + 2), ink)
    for s, (c, r) in CELLS.items():
        n = 28 if s == "result" else 22; x, y = c * PX + (PX - n) // 2, r * PX + (PX - n) // 2
        if s == "result": d.rectangle((x - 2, y - 2, x + n + 1, y + n + 1), ink)
        d.rectangle((x - 1, y - 1, x + n, y + n), (214, 214, 220)); d.rectangle((x - 1, y - 1, x + n - 1, y + n - 1), (38, 38, 44)); back = (150, 146, 128) if s == "result" else (124, 124, 130); d.rectangle((x, y, x + n - 1, y + n - 1), back)
        if s == "book": q = U.icons()["ui_book"]; im.alpha_composite(q, (x + 3, y + 3))
        elif s != "result": im.alpha_composite(U.faint(art[SLOTS[s][2][0]], back), (x + 3, y + 3))
    for i in range(2): d.rectangle((i, i, W - 1 - i, H - 1 - i), None, ((176, 128, 44), (110, 74, 24))[i])
    for x in (3, W - 5):
        for y in (3, H - 5): d.rectangle((x, y, x + 1, y + 1), (250, 226, 142))
    return im
def cell(im, i): c, r = i % COLS, i // COLS; return im.crop((c * PX, r * PX, (c + 1) * PX, (r + 1) * PX))
def dim(im):
    """A gun that is not ready: only its shadow."""
    im = im.convert("RGBA"); r, g, b, a = im.split(); return Image.merge("RGBA", [q.point(lambda v: int(v * .3 + 18)) for q in (r, g, b)] + [a])
