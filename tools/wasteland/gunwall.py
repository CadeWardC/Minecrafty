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

# ---------------------------------------------------------------- building: two gloved hands do it. The right one takes one part after the other out of its frame and pushes it on, the left one holds the gun
ORDER = ["receiver", "barrel", "bolt", "trigger", "magazine", "stock", "extra"]
SPOT = {"barrel": (-.42, .05), "bolt": (-.06, .13), "receiver": (0, 0), "stock": (.42, -.03), "magazine": (-.1, -.25), "trigger": (.13, -.2), "extra": (-.24, -.07)}      # (right, up) for whoever stands in front of it
assert {*ORDER} == {*SLOTS} == {*SPOT}
FIRST, LEG, OUT = 6, 4, .5                    # ticks before the first part, and for every move of a hand. OUT = blocks in front of the wall
EACH = 3 * LEG + 1                            # to the frame, back with the part, push it on
def near(s):
    """Where a part is before it is pushed on: a little away from the gun."""
    x, y = SPOT[s]; q = max(abs(x), abs(y)); return (x, y + .2) if q < .05 else (x * (1 + .22 / q), y * (1 + .22 / q))
GRIP = (.1, -.06, .14)                        # the hand is right of, below and in front of the part it holds
HOLD, REST, FROM = (-.2, -.16, .16), (.17, -.14, .16), {"r": (.6, -1, .5), "l": (-.6, -1, .5)}      # the left hand on the gun, the right one on its grip, and where they come from
TURN = {"barrel": 45}                         # degrees clockwise: lies slanted in its frame, but straight on the gun
RACK = (.4, .02, .16)
def times(parts):
    """When what happens, in ticks: every part (to its frame, out of it, on the gun), the whole gun, the bolt goes back and forward, up for a look, off to the player, done."""
    start = [FIRST + EACH * i for i in range(len(parts))]; on = start[-1] + EACH; gun = on + LEG; back = gun + 4; shut = back + LEG + 1; look = shut + LEG; go = look + 14
    return dict(parts=start, on=on, gun=gun, back=back, shut=shut, look=look, go=go, done=go + LEG + 1)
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
# an arm in a work glove, in pixels from the middle of the fist: right, up, and out of the wall. This is the right one, the left one is its mirror image
ARM = [((-2.5, 2.5), (-2.5, 2), (-3, 2), "glove"), ((-3.5, -2.5), (-1, 1.5), (-3.5, .5), "thumb"), ((-3, 3), (-3, 2.5), (2, 4), "cuff"), ((-2, 2), (-2, 2), (4, 13), "sleeve")]
ARM_UV = {"glove": (0, 0, 8, 8), "thumb": (8, 0, 11, 4), "cuff": (8, 4, 16, 7), "sleeve": (0, 8, 16, 16)}; ARM_SIZE = .8
LEAN, SIDE, PUSH = 52, 24, 34                 # degrees: how far the arm hangs down, how far it goes out to the side, how far it hangs down while it pushes
def arm(side): return [((a, b) if side == "r" else (-b, -a), u, t, k) for (a, b), u, t, k in ARM]
def glove():
    im = Image.new("RGBA", (16, 16), (92, 62, 36, 255)); d = ImageDraw.Draw(im); R = lambda x0, y0, x1, y1, c: d.rectangle((x0, y0, x1, y1), c + (255,))
    R(0, 0, 7, 7, (158, 112, 62)); R(0, 0, 7, 0, (184, 136, 80)); R(0, 5, 7, 7, (140, 96, 52))
    for x in (1, 3, 5): R(x, 0, x, 3, (104, 70, 40))                                       # fingers
    R(1, 4, 5, 4, (122, 84, 46)); R(8, 0, 10, 3, (148, 104, 58)); R(8, 0, 10, 0, (178, 130, 76))
    R(8, 4, 15, 6, (74, 50, 32)); R(8, 4, 15, 4, (112, 78, 48))
    R(0, 8, 15, 15, (70, 82, 66)); [R(x, 8, x, 15, (60, 71, 57)) for x in (3, 8, 13)]; [R(0, y, 15, y, (80, 93, 75)) for y in (10, 14)]
    return im
