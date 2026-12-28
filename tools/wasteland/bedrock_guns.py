"""Bedrock guns in 3D: the same boxes as on Java, how they sit in the hand, aiming along the sights and the scope screen. Called by build_bedrock.py.
Run `python bedrock_guns.py out.png` for a picture of what somebody holding them sees."""
import json
from math import radians as r, degrees, sin, cos, asin, atan2
import numpy as np
from PIL import Image, ImageDraw
import guns
from guns import GUNS

# ---- where a held model ends up. Files count x the other way round, so everything is mirrored first. The numbers are the game's own animations ----
def T(v): m = np.eye(4); m[:3, 3] = v; return m
def R(x, y, z):
    x, y, z = r(x), r(y), r(z); m = np.eye(4)
    X = np.array([[1, 0, 0], [0, cos(x), -sin(x)], [0, sin(x), cos(x)]]); Y = np.array([[cos(y), 0, sin(y)], [0, 1, 0], [-sin(y), 0, cos(y)]]); Z = np.array([[cos(z), -sin(z), 0], [sin(z), cos(z), 0], [0, 0, 1]])
    m[:3, :3] = Z @ Y @ X; return m
P = lambda p: np.array((-p[0], p[1], p[2]))
def bone(pivot, pos, rot, scale=1): return T(P(pivot) + P(pos)) @ R(-rot[0], -rot[1], rot[2]) @ np.diag([scale] * 3 + [1.]) @ T(-P(pivot))
HELD = T(P((-6, 15 - 24, 1)))                                       # a model fixed to the hand starts at the hand's own point, less 24
FIRST = bone((-5, 22, 0), (13.5, -10, 12), (95, -45, 115)) @ bone((-6, 15, 1), (0, 0, -1), (0, 0, 0)) @ HELD
THIRD = bone((-5, 22, 0), (0, 0, 0), (-18, 0, 0)) @ HELD
EYE = np.array((0, 24, 0))                                          # looks along +z, its right is -x
def pose(hand, pivot, at, turn, scale):
    """The animation that puts `pivot` of a gun at `at`, turned by `turn`, whatever the hand does."""
    L = np.linalg.inv(hand) @ T(at) @ turn; q = L[:3, :3]
    pos = P(L[:3, 3]) - np.array(pivot); y = asin(max(-1, min(1, -q[2, 0]))); x, z = atan2(q[2, 1], q[2, 2]), atan2(q[1, 0], q[0, 0])
    return dict(position=[round(float(v), 3) for v in pos], rotation=[round(-degrees(x), 3), round(-degrees(y), 3), round(degrees(z), 3)], scale=scale)
UP = "(variable.is_enchanted || query.is_enchanted)"                 # is it aimed? An aimed gun carries an enchantment, see scripts/guns.js
LENS_AT = 5                                                         # ticks from aiming to the scope screen: the gun is up and out of sight by then
ZOOM, FAR = .8, 7.4                                                 # how large a gun is in front of the eyes, and how far away its rear sight
def poses(g, s="none"):
    e = guns.eye(g, s); pivot = (0, e, 12); small = guns.ends(g)[1] - guns.ends(g)[0] < 20; front = R(0, 180, 0); see = lambda right, up, far: EYE + np.array((-right, up, far))
    hip = pose(FIRST, pivot, see(5.4, -(16.2 - e) * ZOOM - 1.2, 11.5 if small else 9.5), R(0, 180 - 2, 0), ZOOM); aim = pose(FIRST, pivot, see(0, 0, 9.5 if small else FAR), front, ZOOM)
    k = .62; grip = np.array((0, 5.6 - e, 11 - 12)) * k; third = pose(THIRD, pivot, P(np.array((-6, 12.4, -1.5)) - grip), np.eye(4), k)
    return pivot, hip, aim, third
TILT = R(0, 45, 0) @ R(-20, 0, 0) @ R(0, 0, 25)                       # reloading: the gun turns its side to the eyes, muzzle up, so what goes in shows
def reloading(g, s="none"):
    pivot = poses(g, s)[0]; e = pivot[1]; small = guns.ends(g)[1] - guns.ends(g)[0] < 20
    k = .62; grip = np.array((0, 5.6 - e, 11 - 12)) * k
    return pose(FIRST, pivot, EYE + np.array((-3.6, -1.6 if small else -3.4, 14 if small else 17)), TILT @ R(0, 180, 0), ZOOM), pose(THIRD, pivot, P(np.array((-6, 12.4, -1.5)) - grip), R(16, 0, 0), k)
# how long the reload still takes is a cooldown the script starts: the game tells every phone about it
LEFT = "query.cooldown_time_remaining('wl:reload')"; RL = f"({LEFT} > 0.0)"
def moving(g):
    """What comes out of the gun, by how much time is left: out, away, and back in. A shell goes in every time the wait starts again."""
    y, z = guns.clip_way(g); gone = f"(variable.wl_all - {LEFT})"
    if GUNS[g]["shells"]: out = f"math.clamp(1.0 - {gone} / 0.35, 0.0, 1.0)"; hide = f"({gone} < 0.03 ? 0.0 : 1.0)"
    else: out = f"math.min(math.clamp(({gone} - 0.18) / 0.2, 0.0, 1.0), math.clamp(({LEFT} - 0.12) / 0.2, 0.0, 1.0))"; hide = f"({out} > 0.98 ? 0.0 : 1.0)"
    return {"position": [0, f"{y} * {out}" if y else 0, f"{z} * {out}" if z else 0], "scale": hide}

SCREENS = {"scope": "§s§c§1", "sniper": "§s§c§2", "compact": "§s§c§3", "sniper4": "§s§c§4", "sniper12": "§s§c§5"}                   # titles nobody can read. The screen in the pack looks for them
AMMO = "§0§1§2§r"                                                    # what an ammo line starts with
MODES = ["§0§1§3§r", "§0§1§4§r", "§0§1§5§r"]                         # and then what the gun does, see guns.MODES. Nobody sees these, only the screen below reads them
def lens(k):
    """Black all around, a round hole and a crosshair."""
    n = 512; im = Image.new("RGBA", (n, n), (0, 0, 0, 255)); d = ImageDraw.Draw(im); a, b = 26, n - 27; m = n // 2; ink = (0, 0, 0, 235)
    for i in range(14): d.ellipse((a + i, a + i, b - i, b - i), fill=(0, 0, 0, 255 - i * 18))
    d.ellipse((a + 14, a + 14, b - 14, b - 14), fill=(0, 0, 0, 0)); d.ellipse((a, a, b, b), outline=(44, 48, 56, 255), width=3)
    if k == "compact":
        for a0, a1 in ((150, 180), (0, 30)): d.arc((m - 74, m - 74, m + 74, m + 74), a0, a1, fill=ink, width=5)
        d.arc((m - 74, m - 74, m + 74, m + 74), 180, 360, fill=ink, width=5); d.line((m, m + 26, m, m + 120), fill=ink, width=3)
        for i in range(1, 4): d.line((m - 22 + i * 5, m + 26 + i * 26, m + 22 - i * 5, m + 26 + i * 26), fill=ink, width=3)
    elif k == "scope":
        for x, y in ((1, 0), (0, 1)):
            for s in (-1, 1): d.line((m + x * s * 60, m + y * s * 60, m + x * s * 230, m + y * s * 230), fill=ink, width=6)
            d.line((m - x * 60, m - y * 60, m + x * 60, m + y * 60), fill=ink, width=2)
        for i in range(1, 5): d.line((m - (10 if i % 2 else 16), m + i * 22, m + (10 if i % 2 else 16), m + i * 22), fill=ink, width=2)
    elif k == "sniper4":
        for x, y in ((1, 0), (0, 1)):
            for s in (-1, 1): d.line((m + x * s * 110, m + y * s * 110, m + x * s * 230, m + y * s * 230), fill=ink, width=8)
            d.line((m - x * 110, m - y * 110, m + x * 110, m + y * 110), fill=ink, width=2)
        for i in range(-3, 4):
            if i: d.ellipse((m + i * 28 - 3, m - 3, m + i * 28 + 3, m + 3), fill=ink); d.ellipse((m - 3, m + i * 28 - 3, m + 3, m + i * 28 + 3), fill=ink)
    elif k == "sniper12":
        d.line((a, m, b, m), fill=ink, width=1); d.line((m, a, m, b), fill=ink, width=1)
        for i in range(-12, 13):
            if i: q = 11 if i % 4 == 0 else 5; d.line((m + i * 17, m - q, m + i * 17, m + q), fill=ink, width=1); d.line((m - q, m + i * 17, m + q, m + i * 17), fill=ink, width=1)
        for i in range(1, 6):
            for s in range(-i, i + 1):
                if s: d.point([(m + s * 17 + u, m + i * 34 + v) for u in (-1, 0, 1) for v in (-1, 0, 1)], fill=ink)
        for s in (-1, 1): d.line((m + s * 214, m, m + s * 230, m), fill=ink, width=9)
        d.line((m, m + 214, m, m + 230), fill=ink, width=9)
    else:
        d.line((a, m, b, m), fill=ink, width=2); d.line((m, a, m, b), fill=ink, width=2)
        for i in range(-7, 8):
            if i: q = 5 if i % 2 else 9; d.line((m + i * 26, m - q, m + i * 26, m + q), fill=ink, width=2); d.line((m - q, m + i * 26, m + q, m + i * 26), fill=ink, width=2)
        for s in (-1, 1): d.line((m + s * 190, m, m + s * 230, m), fill=ink, width=7)
        d.line((m, m + 190, m, m + 230), fill=ink, width=7)
    d.ellipse((m - 3, m - 3, m + 3, m + 3), fill=(214, 30, 24, 255)); return im
def screen():
    """The part of the game's own screen that shows the scope. It covers the view, and the hotbar stays."""
    def view(k, code):
        side = lambda f, t: {"type": "image", "texture": "textures/ui/wl/lens_black", "size": ["200%", "100%"], "anchor_from": f, "anchor_to": t}
        return {"type": "panel", "size": ["100%", "100%"], "layer": 1, "controls": [{"glass": {"type": "image", "texture": f"textures/ui/wl/lens_{k}", "size": ["100%y", "100%"], "controls": [{"left": side("left_middle", "right_middle")}, {"right": side("right_middle", "left_middle")}]}}],
            "bindings": [{"binding_name": "#hud_title_text_string", "binding_name_override": "#wl_title", "binding_type": "global"}, {"binding_type": "view", "source_property_name": f"(#wl_title = '{code}')", "target_property_name": "#visible"}]}
    hide = "(not (" + " or ".join(f"(#wl_title = '{c}')" for c in SCREENS.values()) + "))"
    # the line above the hotbar: the ammo has its own place next to the hotbar, everything else stays where the game puts it
    # the game's own $actionbar_text can only be shown. To look for something in it, it has to be copied first
    copy = {"$atext": "$actionbar_text"}; none = lambda k: f"(($atext - '{k}') = $atext)"; has = lambda k: {**copy, "visible": f"(not {none(k)})"}; fade = "@hud.anim_actionbar_text_alpha_out"
    label = {"type": "label", "color": "$tool_tip_text", "layer": 31, "text": "$actionbar_text", "shadow": True, "localize": False, "alpha": fade}
    bars = {"wl_bar_plain": {"type": "image", "size": ["100%c + 12px", "100%c + 5px"], "offset": [0, "50%-76px"], "texture": "textures/ui/hud_tip_text_background", "alpha": "@hud.anim_actionbar_text_background_alpha_out", "controls": [{"actionbar_message": {**label, "anchor_from": "center", "anchor_to": "center", "enable_profanity_filter": True}}]},
        "wl_bar_ammo": {**label, "anchor_from": "bottom_middle", "anchor_to": "bottom_left", "offset": [106, -5], "font_scale_factor": 1.2},
        "wl_bar_mode": {**label, "text": "$mode", "anchor_from": "bottom_middle", "anchor_to": "bottom_right", "offset": [-106, -5], "font_scale_factor": 1.2},
        "hud_actionbar_text": {"type": "panel", "size": ["100%", "100%"], "offset": [0, 0], "controls": [{"wl_plain@hud.wl_bar_plain": {**copy, "visible": none(AMMO)}}, {"wl_ammo@hud.wl_bar_ammo": has(AMMO)}, *({f"wl_mode_{n.lower()}@hud.wl_bar_mode": {"$mode": n, **has(k)}} for n, k in zip(guns.MODES, MODES))]}}
    return {"namespace": "hud", **bars, **{f"wl_lens_{k}": view(k, c) for k, c in SCREENS.items()},
        "hud_title_text": {"bindings": [{"binding_name": "#hud_title_text_string", "binding_name_override": "#wl_title", "binding_type": "global"}, {"binding_type": "view", "source_property_name": hide, "target_property_name": "#visible"}]},
        "root_panel": {"modifications": [{"array_name": "controls", "operation": "insert_front", "value": [{f"wl_lens_{k}@hud.wl_lens_{k}": {}} for k in SCREENS]}]}}

def build(B):
    w, RP = B["w"], B["RP"]; tight = lambda d: json.dumps(d, separators=(",", ":")); guns.palette().save(B["os"].path.join(_mk(B, "textures/entity"), "wl_guns.png")); moves = {}
    for g, s in guns.variants():
        v = guns.vid(g, s); piv, hip, aim, third = poses(g, s); loop = lambda p: {"loop": True, "bones": {"gun": p}}
        if s in guns.LENS: moves |= {f"animation.wl.{v}.raise": {"loop": "hold_on_last_frame", "animation_length": .12, "bones": {"gun": aim}}, f"animation.wl.{v}.gone": loop({**aim, "scale": 0})}
        moves |= {f"animation.wl.{v}.hip": loop(hip), f"animation.wl.{v}.aim": loop(aim), f"animation.wl.{v}.third": loop(third)}
        r1, r3 = reloading(g, s); moves |= {f"animation.wl.{v}.reload": {"loop": True, "bones": {"gun": r1, "clip": moving(g)}}, f"animation.wl.{v}.reload3": {"loop": True, "bones": {"gun": r3, "clip": moving(g)}}}
    # third person: others only see the arms, because nobody is told how long somebody else takes
    fp = lambda t: f"variable.is_first_person ? 0.0 : ({t})"; wave = "math.sin(query.anim_time * 400.0)"; ease = "math.min(query.anim_time * 6.0, 1.0)"
    moves["animation.wl.arms.reload"] = {"loop": True, "bones": {"rightArm": {"rotation": [fp(f"-14.0 * {ease}"), fp(f"-16.0 * {ease}"), 0]}, "leftArm": {"rotation": [fp(f"(-52.0 - 16.0 * {wave}) * {ease}"), fp(f"(34.0 + 6.0 * {wave}) * {ease}"), 0]}, "head": {"rotation": [fp(f"10.0 * {ease}"), 0, 0]}}}
    moves["animation.wl.arms.still"] = {"animation_length": .05, "bones": {"leftArm": {"rotation": [0, 0, 0]}}}
    w(RP, "animations/guns.json", {"format_version": "1.10.0", "animations": moves})
    # a gun that is aimed carries an enchantment, because that is something the game tells everybody about an item in the hand. It does not shine
    def st(anim, *to, blend=.14): return {"animations": [anim], "transitions": [{k: q} for k, q in to], **({"blend_transition": blend} if blend else {})}
    out = ("third", "!c.is_first_person"); down = f"!{UP}"; note = {"on_entry": [f"variable.wl_all = {LEFT};"]}
    load = {"reload": {**note, **st("reload", out, ("hip", f"!{RL}"))}, "third": st("third", ("hip", "c.is_first_person"), ("reload3", RL)), "reload3": {**note, **st("reload3", ("hip", "c.is_first_person"), ("third", f"!{RL}"))}}
    w(RP, "animation_controllers/guns.json", {"format_version": "1.10.0", "animation_controllers": {"controller.animation.wl.gun": {"initial_state": "hip", "states": {
        "hip": st("hip", ("reload", RL), ("aim", UP), out), "aim": st("aim", ("reload", RL), ("hip", down), out), **load}},
        # with a scope: up to the eye, out of sight while the scope screen is on, and back down
        "controller.animation.wl.gun_lens": {"initial_state": "hip", "states": {
        "hip": st("hip", ("reload", RL), ("raise", UP), out), "raise": st("raise", ("hip", down), out, ("gone", "query.all_animations_finished")),
        "gone": st("gone", ("back", down), out, blend=0), "back": st("aim", ("hip", "1.0")), **load}}}})
    for g, s, m, u in guns.looks():
        v, a = guns.vid(g, s, m, u), guns.vid(g, s); body, loose = [], []
        for cubes, x0, y0, z0, x1, y1, z1, c in [(o, *q) for o, bs in ((body, guns.shape(g, s, m, u, clip=False)), (loose, guns.clip(g))) for q in guns.cubes(bs)]:
            size = [round(q, 3) for q in (x1 - x0, y1 - y0, z1 - z0)]; uv = guns.swatch(c); f = lambda n: {"uv": list(uv), "uv_size": [round(min(8, max(1, n)), 2), 8]}
            cubes.append({"origin": [round(q, 3) for q in (x0, y0, z0)], "size": size, "uv": {k: f(size[2] if k in ("east", "west") else size[0]) for k in ("north", "south", "east", "west", "up", "down")}})
        w(RP, f"models/entity/guns/{v}.geo.json", tight({"format_version": "1.16.0", "minecraft:geometry": [{"description": {"identifier": f"geometry.wl_gun_{v}", "texture_width": 32, "texture_height": 32, "visible_bounds_width": 5, "visible_bounds_height": 5, "visible_bounds_offset": [0, 1, 0]},
            "bones": [{"name": "gun", "binding": "q.item_slot_to_bone_name(c.item_slot)", "pivot": list(poses(g, s)[0]), "cubes": body}, {"name": "clip", "parent": "gun", "pivot": [0, guns.clip(g)[0][1], guns.clip(g)[0][0]], "cubes": loose}]}]}) + "\n")
        w(RP, f"attachables/guns/{v}.json", tight({"format_version": "1.10.0", "minecraft:attachable": {"description": {"identifier": f"wl:{v}", "materials": {"default": "entity_alphatest", "enchanted": "entity_alphatest"},
            "textures": {"default": "textures/entity/wl_guns", "enchanted": "textures/misc/enchanted_item_glint"}, "geometry": {"default": f"geometry.wl_gun_{v}"},
            "animations": {"hold": "controller.animation.wl.gun" + "_lens" * (s in guns.LENS), **{k: f"animation.wl.{a}.{k}" for k in ("hip", "aim", "third", "reload", "reload3", *(("raise", "gone") if s in guns.LENS else ()))}}, "scripts": {"animate": ["hold"]}, "render_controllers": ["controller.render.item_default"]}}}) + "\n")
    for k in SCREENS: w(RP, f"textures/ui/wl/lens_{k}.png", lens(k))
    w(RP, "textures/ui/wl/lens_black.png", Image.new("RGBA", (4, 4), (0, 0, 0, 255))); w(RP, "ui/hud_screen.json", json.dumps(screen(), indent=2, ensure_ascii=False) + "\n")
def _mk(B, path): p = B["os"].path.join(B["RP"], path); B["os"].makedirs(p, exist_ok=True); return p

# ---- a picture of what somebody sees, through the same chain of bones as in the game ----
def draw(q, how, W=480, H=270, half=.7, out=0):
    im = Image.new("RGB", (W, H), (126, 164, 214)); d = ImageDraw.Draw(im); d.rectangle((0, H // 2, W, H), fill=(150, 128, 88)); z = np.full((H, W), 1e9); px = np.array(im).astype(float)
    piv, *ps = poses(*q[:2]); p = ps[how] if how < 3 else reloading(*q[:2])[0]; wy, wz = guns.clip_way(q[0]); M = FIRST @ bone(piv, p["position"], p["rotation"], max(p["scale"], 1e-6))
    for x0, y0, z0, x1, y1, z1, c in guns.cubes(guns.shape(*q, clip=False)) + [(a, b + wy * out, c + wz * out, d, e + wy * out, f + wz * out, k) for a, b, c, d, e, f, k in guns.cubes(guns.clip(q[0]))]:
        V = np.array([[*P((x, y, zz)), 1] for x in (x0, x1) for y in (y0, y1) for zz in (z0, z1)]).T; V = (M @ V)[:3].T - EYE; V[:, 0] *= -1
        for f, sh in (((0, 1, 3, 2), .8), ((4, 5, 7, 6), .8), ((0, 1, 5, 4), .55), ((2, 3, 7, 6), 1.1), ((0, 2, 6, 4), .7), ((1, 3, 7, 5), .9)):
            pts = _clip([V[i] for i in f])
            if len(pts) < 3: continue
            S = [(W / 2 + a / e / half * H / 2, H / 2 - b / e / half * H / 2, e) for a, b, e in pts]
            for i in range(1, len(S) - 1): _tri(px, z, S[0], S[i], S[i + 1], np.minimum(255, np.array(guns.PAL[c]) * sh))
    im = Image.fromarray(px.astype(np.uint8)); d = ImageDraw.Draw(im); d.line((W // 2 - 5, H // 2, W // 2 + 5, H // 2), fill=(255, 255, 255)); d.line((W // 2, H // 2 - 5, W // 2, H // 2 + 5), fill=(255, 255, 255)); return im
def _clip(p, n=.8):
    o = []
    for a, b in zip(p, p[1:] + p[:1]):
        if a[2] >= n: o.append(a)
        if (a[2] >= n) != (b[2] >= n): o.append(a + (b - a) * (n - a[2]) / (b[2] - a[2]))
    return o
def _tri(px, zb, a, b, c, col):
    H, W = zb.shape; x0, x1 = max(0, int(min(a[0], b[0], c[0]))), min(W, int(max(a[0], b[0], c[0])) + 2); y0, y1 = max(0, int(min(a[1], b[1], c[1]))), min(H, int(max(a[1], b[1], c[1])) + 2)
    if x0 >= x1 or y0 >= y1: return
    X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); D = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
    if abs(D) < 1e-9: return
    u = ((b[1] - c[1]) * (X - c[0]) + (c[0] - b[0]) * (Y - c[1])) / D; v = ((c[1] - a[1]) * (X - c[0]) + (a[0] - c[0]) * (Y - c[1])) / D; t = 1 - u - v
    e = 1 / np.maximum(1e-9, u / a[2] + v / b[2] + t / c[2]); m = (u >= 0) & (v >= 0) & (t >= 0) & (e < zb[y0:y1, x0:x1]); zb[y0:y1, x0:x1][m] = e[m]; px[y0:y1, x0:x1][m] = col
if __name__ == "__main__":
    import sys
    V = [(g, "none") for g in guns.GUNS] + [("rifle", "red_dot"), ("pistol", "red_dot"), ("hunting", "scope", "silencer", "bipod")]; sh = Image.new("RGB", (4 * 484, (2 * len(V) + 3) // 4 * 274))
    for i, q in enumerate(V):
        for h in (0, 1): sh.paste(draw(q, h), ((2 * i + h) % 4 * 484, (2 * i + h) // 4 * 274))
    sh.save(sys.argv[1])
