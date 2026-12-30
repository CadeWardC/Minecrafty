"""Wasteland guns: numbers, 3D shapes and sounds, shared by both editions."""
import numpy as np
from PIL import Image

# ---- numbers ----
# damage is in half hearts per bullet (a zombie has 20), spread in degrees, range in blocks: full damage up to it, half after, gone at twice the range.
# delay and reload are in ticks (20 per second). shells=True loads one round at a time. pierce = how many bodies a bullet goes through.
def G(name, ammo, mag, damage, delay, auto, reload, hip, aim, rng, recoil, scopes, pellets=1, shells=False, pierce=1, tip="", own=""):
    return dict(own=own, name=name, ammo=ammo, mag=mag, damage=damage, delay=delay, auto=auto, reload=reload, hip=hip, aim=aim, range=rng, recoil=recoil, scopes=scopes, pellets=pellets, shells=shells, pierce=pierce, tip=tip)
GUNS = {
    "pistol":  G("Pistol", "ammo_pistol", 15, 6, 3, False, 28, 2.0, 0.8, 24, 0.8, ["red_dot"], tip="Quick and cheap"),
    "magnum":  G("Magnum", "ammo_magnum", 8, 16, 8, False, 36, 2.5, 0.6, 36, 3.5, ["red_dot", "compact", "scope"], pierce=2, tip="Goes through two bodies"),
    "smg":     G("SMG", "ammo_pistol", 50, 4, 2, True, 40, 3.5, 1.8, 18, 0.4, ["red_dot", "compact"], tip="Fast, best up close"),
    "pump":    G("Pump Shotgun", "ammo_shell", 8, 4, 17, False, 10, 6.0, 4.5, 10, 3.5, ["red_dot"], pellets=8, shells=True, tip="8 pellets a shell"),
    "auto_shotgun": G("Auto Shotgun", "ammo_shell", 10, 3, 7, False, 10, 7.0, 5.5, 9, 2.5, ["red_dot"], pellets=8, shells=True, tip="As fast as you can click"),
    "rifle":   G("Assault Rifle", "ammo_rifle", 40, 7, 3, True, 44, 2.5, 0.9, 40, 0.7, ["red_dot", "compact", "scope"], tip="Good at everything"),
    "hunting": G("Hunting Rifle", "ammo_rifle", 15, 24, 14, False, 52, 4.0, 0.3, 80, 3.5, ["red_dot", "compact", "scope", "sniper4", "sniper", "sniper12"], pierce=3, tip="Goes through three bodies"),
    "lmg":     G("LMG", "ammo_rifle", 100, 6, 2, True, 100, 4.0, 2.0, 36, 0.6, ["red_dot", "compact", "scope"], tip="100 rounds, slow to reload"),
    # found, never crafted
    "rocket":  G("Rocket Launcher", "ammo_rocket", 1, 60, 10, False, 60, 0, 0, 60, 6.0, [], own="rocket", tip="Blows up a whole crowd. Blocks are safe"),
    "minigun": G("Minigun", "ammo_rifle", 200, 5, 1, True, 120, 5.0, 3.0, 32, 0.35, [], own="spin", tip="Needs a moment to spin up"),
    "flamer":  G("Flamethrower", "ammo_flame", 80, 2, 2, True, 60, 9.0, 7.0, 5, 0.05, [], pellets=2, pierce=6, own="flame", tip="Burns everything close by"),
    "railgun": G("Railgun", "ammo_slug", 4, 90, 36, False, 70, 0.6, 0, 90, 6.0, [], pierce=30, own="rail", tip="One shot goes through a whole row, shields too"),
}
FOUND = ("rocket", "minigun", "flamer", "railgun")       # only in the dangerous places, see world.py and people.py. No attachments
BENCH = [g for g in GUNS if g not in FOUND]              # these can be built, and take accessories
PLAINLY = ("rocket", "flame", "rail")                    # what `own` guns take no special rounds
FLAME = dict(burn=5)                                     # seconds
SPIN = 14                                                # ticks a minigun turns before it fires
# while aiming: spread, recoil and range are multiplied. zoom = how much closer things look
# Java can only do up to 2 and the 10 of a spyglass, which the two strongest use (GLASS)
SCOPES = {
    "red_dot": dict(name="Red Dot Sight", spread=0.6, recoil=0.85, range=1.2, zoom=1.3, tip="1.3x. Fits every gun"),
    "compact": dict(name="Compact Scope", spread=0.48, recoil=0.8, range=1.35, zoom=1.6, tip="1.6x. Magnum, SMG, rifles and LMG"),
    "scope":   dict(name="Rifle Scope", spread=0.35, recoil=0.75, range=1.6, zoom=2, tip="2x. Magnum, rifles and LMG"),
    "sniper4":  dict(name="Marksman Scope", spread=0.2, recoil=0.72, range=1.8, zoom=4, tip="4x. Hunting Rifle only", java="2x, but far steadier than a Rifle Scope. Hunting Rifle only"),
    "sniper":   dict(name="Sniper Scope", spread=0.1, recoil=0.7, range=2.0, zoom=8, tip="8x. Hunting Rifle only", java="10x. Hunting Rifle only"),
    "sniper12": dict(name="Long Range Scope", spread=0.04, recoil=0.65, range=2.6, zoom=12, tip="12x, and reaches the farthest. Hunting Rifle only", java="10x, and reaches the farthest. Hunting Rifle only"),
}
NONE = dict(name="No scope", spread=1, recoil=1, range=1, zoom=1.15)
# accessories, fitted at the bench like scopes. One in each place: at the muzzle, under the barrel, the magazine, the trigger and a charm.
# Numbers multiply what the gun has: damage, noise, spread without aiming (hip) and aiming (aim), range, recoil (recoil_aim: only while aiming), reload, delay between shots, mag
PLAIN = ["pistol", "magnum", "smg", "rifle", "hunting", "lmg"]; SHOTGUNS = ["pump", "auto_shotgun"]
PARTS = {
    "silencer":    dict(name="Silencer", slot="muzzle", fits=["pistol", "smg", "rifle", "hunting"], damage=.9, noise=.2, tip="Few zombies hear you. 10% less damage"),
    "choke":       dict(name="Choke", slot="muzzle", fits=SHOTGUNS, hip=.55, aim=.55, range=1.5, tip="Tighter spread, hits farther"),
    "long_barrel": dict(name="Long Barrel", slot="muzzle", fits=PLAIN, range=1.4, slow=10, tip="Reaches 40% farther. Takes half a second to aim"),
    "bayonet":     dict(name="Bayonet", slot="muzzle", fits=["pump", "rifle", "hunting"], stab=9, tip="Stabs whatever you hit up close, even with an empty gun"),
    "ext_mag":     dict(name="Extended Mag", slot="mag", fits=BENCH, mag=1.5, tip="Half as many shots again"),
    "quick_mag":   dict(name="Quick Mag", slot="mag", fits=PLAIN, reload=.6, tip="Reloads 40% faster"),
    "shell_holder": dict(name="Shell Holder", slot="mag", fits=SHOTGUNS, reload=.5, tip="Loads shells twice as fast"),
    "flashlight":  dict(name="Flashlight", slot="rail", fits=BENCH, reach=20, wide=.3, tip="Lights up the dark. Sneak to switch it: F on Java, Use on Bedrock"),
    "laser":       dict(name="Laser", slot="rail", fits=BENCH, hip=.5, reach=40, tip="Twice as accurate without aiming"),
    "launcher":    dict(name="Grenade Launcher", slot="rail", fits=["rifle", "lmg"], wait=100, tip="Fires a Grenade. Sneak and press F on Java, Use on Bedrock"),
    "foregrip":    dict(name="Foregrip", slot="rail", fits=["smg", "lmg"], recoil=.5, tip="Half the recoil"),
    "bipod":       dict(name="Bipod", slot="rail", fits=["rifle", "hunting", "lmg"], recoil_aim=.1, aim=.6, tip="Almost no recoil while you aim"),
    "rapid_trigger": dict(name="Rapid Trigger", slot="trigger", fits=["pistol", "magnum", "pump", "auto_shotgun", "rifle", "hunting"], delay=.7, recoil=1.4, tip="Shoots faster, kicks harder"),
    "lucky_charm": dict(name="Lucky Charm", slot="charm", fits=BENCH, luck=30, scrap=(1, 2), tip="Now and then a kill leaves a bit more scrap"),
}
MUZZLES = [k for k, p in PARTS.items() if p["slot"] == "muzzle"]
UNSEEN = [k for k, p in PARTS.items() if p["slot"] in ("mag", "trigger", "charm")]     # these don't show on the gun
SLOTS = {"muzzle": "mz", "rail": "rail", "mag": "mg", "trigger": "tr", "charm": "ch"}  # the short names in a gun's data
RAILS = [k for k, p in PARTS.items() if p["slot"] == "rail"]
# how far a shot is heard. Up to `most` zombies come to look, at most once in `every` ticks
NOISE = dict(pistol=24, magnum=36, smg=24, pump=36, auto_shotgun=36, rifle=32, hunting=44, lmg=36, rocket=48, minigun=44, flamer=20, railgun=40); HEARD = dict(most=3, every=20)
# special rounds fit every gun. Whatever lies in the hotbar is loaded first. burn in seconds, stun in ticks, pierce = more bodies, hard = more damage to Tanks and Riot zombies
SPECIAL = {
    "fire":  dict(item="ammo_fire", name="Fire Rounds", short="Fire", burn=5, tip="Sets zombies on fire"),
    "shock": dict(item="ammo_shock", name="Shock Rounds", short="Shock", stun=80, tip="Stuns zombies and drops a riot shield"),
    "ap":    dict(item="ammo_ap", name="Piercing Rounds", short="Piercing", pierce=2, hard=1.5, tip="Goes through bodies and riot shields"),
}
def variants():
    for g, d in GUNS.items():
        for s in ["none"] + d["scopes"]: yield g, s
def looks():
    """Every way a gun can look: gun, scope, what is at the muzzle and under the barrel. The other parts do not show."""
    for g, s in variants():
        for m in ["none"] + [k for k in MUZZLES if g in PARTS[k]["fits"]]:
            for u in ["none"] + [k for k in RAILS if g in PARTS[k]["fits"]]: yield g, s, m, u
def vid(g, s, m="none", u="none"): return g + "".join(f"_{k}" for k in (s, m, u) if k != "none")
def stats(g, s):
    d, a = GUNS[g], SCOPES.get(s, NONE)
    return dict(d, aim=d["aim"] * a["spread"], recoil_aim=d["recoil"] * a["recoil"], range_aim=round(d["range"] * a["range"]), zoom=a["zoom"])
def trigger(m="none"):
    """Java: what makes hitting pull the trigger. The game calls a hit with a piercing weapon to a function through an enchantment. Only a bayonet reaches anything."""
    return {"minecraft:piercing_weapon": {"deals_knockback": m == "bayonet", "dismounts": False}, "minecraft:enchantments": {"wl:trigger": 1}, "minecraft:enchantment_glint_override": False, "minecraft:tooltip_display": {"hidden_components": ["minecraft:enchantments"]},
            "minecraft:attack_range": {"max_reach": 3.0, "max_creative_reach": 3.0} if m == "bayonet" else {"min_reach": 0.0, "max_reach": 0.0, "min_creative_reach": 0.0, "max_creative_reach": 0.0, "hitbox_margin": 0.0}}
def fit_code(i): return 51 + i + (i >= 9)       # which click fits part number i on Java. 60 takes everything off
def effects(k):
    """What a part does to which number, in percent of what it was."""
    d = PARTS[k]; o = {q: d[q] for q in ("damage", "noise", "hip", "aim", "reload", "delay", "mag") if q in d}
    if "range" in d: o |= {"range": d["range"], "range_aim": d["range"]}
    if "recoil" in d: o |= {"recoil": d["recoil"], "recoil_aim": d["recoil"]}
    if "recoil_aim" in d: o["recoil_aim"] = d["recoil_aim"]
    return o
def mag(g, mg="none"): return int(GUNS[g]["mag"] * PARTS.get(mg, {}).get("mag", 1))
def tooltip(g, s, m="none", u="none", more=()):
    d = GUNS[g]; L = [d["tip"], f"Damage {d['damage']}" + (f" x{d['pellets']}" if d["pellets"] > 1 else "") + (", 10% less" if m == "silencer" else "") + f"   Magazine {mag(g, 'ext_mag' if 'ext_mag' in more else 'none')}"]
    fit = [{**SCOPES, **PARTS}[q]["name"] for q in (s, m, u, *more) if q != "none"]
    return L + (["Fitted: " + ", ".join(fit)] if fit else [])

# ---- shapes: boxes seen from the side (z0, y0, z1, y1, half width, colour). The muzzle points to low z; the grip sits near z 10, y 5 ----
PAL = dict(black=(66, 70, 80), dark=(92, 98, 111), metal=(126, 135, 150), steel=(168, 178, 192), light=(206, 215, 226), wood=(158, 104, 62), wood2=(118, 76, 46), olive=(118, 128, 82), brass=(206, 160, 66), red=(214, 44, 36), glass=(96, 168, 206), tan=(156, 134, 98))
TRIG = [(6.6, 5.6, 9.4, 6.1, .35, "dark"), (6.6, 6.1, 7.1, 7.4, .35, "dark"), (8.1, 6.1, 8.5, 7.4, .2, "steel")]
SHAPES = {
 "pistol": [(2, 8.6, 12.6, 11, 1, "metal"), (1.6, 9.2, 2, 10.4, .5, "black"), (3.5, 7.4, 12.2, 8.6, .9, "black"), (9.4, 2.6, 12.4, 7.4, .9, "black"), (9.1, 2, 12.7, 2.6, 1, "dark"), (9.4, 10, 12, 10.6, 1.05, "dark"), *TRIG],
 "magnum": [(-2, 9, 13.4, 11.4, 1.2, "steel"), (-1, 11.4, 9, 11.8, .5, "metal"), (-2.4, 9.6, -2, 10.8, .55, "black"), (1, 7.6, 13, 9, 1.05, "light"), (9.6, 2, 13.2, 7.6, 1.05, "wood"), (9.3, 1.5, 13.6, 2, 1.1, "metal"), (10, 9.8, 13, 10.8, 1.28, "metal"), *TRIG],
 "smg": [(1, 7.6, 15, 11.4, 1.3, "dark"), (-2.6, 9, 1, 10.4, .6, "black"), (3, 11.4, 6, 11.9, .5, "steel"), (9.4, 2.6, 12.4, 7.6, 1, "black"), (9.8, -3.4, 12, 2.6, .8, "metal"), (15, 9, 20, 9.8, .4, "metal"), (20, 6, 20.8, 10.4, .9, "metal"), (4, 8.6, 9, 9.6, 1.38, "black"), *TRIG],
 "pump": [(-12, 10, 6, 11.3, .65, "metal"), (-10, 8.5, 6, 9.7, .65, "dark"), (-5.5, 8, 2, 10, 1.15, "wood"), (-4.5, 8.4, 1, 8.8, 1.22, "wood2"), (5, 7.6, 14, 11.5, 1.1, "dark"), (7, 9.4, 10.4, 10.7, 1.16, "steel"), (13, 6.4, 17, 9.8, .9, "wood"), (17, 5.2, 25, 9.8, 1, "wood"), (25, 5, 25.8, 10, 1.05, "black"), *TRIG],
 "auto_shotgun": [(-11, 9.9, 4, 11.4, .8, "black"), (-9, 8.2, 4, 9.7, .7, "metal"), (-6, 7.8, 3, 11, 1.2, "black"), (-5, 9.6, 2, 10, 1.27, "metal"), (3, 7.6, 14.5, 11.8, 1.25, "dark"), (6.5, 9.6, 10.5, 10.9, 1.3, "steel"), (9.6, 2.4, 12.4, 7.6, .95, "black"), (14.5, 8.2, 24, 10.8, .9, "black"), (18, 6, 24, 8.2, .9, "black"), (24, 5.6, 24.8, 11, 1, "dark"), *TRIG],
 "rifle": [(-13, 9.4, -6, 10.5, .5, "metal"), (-14.4, 9.1, -13, 10.8, .75, "black"), (-6, 8.2, 3, 11.4, 1.15, "black"), (-5, 9.6, 2, 10, 1.22, "metal"), (3, 7.6, 14, 11.6, 1.05, "dark"), (6, 9.8, 9.4, 10.8, 1.1, "metal"), (3.4, 4.4, 6.2, 7.6, .75, "metal"), (2.8, 1.6, 5.6, 4.4, .75, "metal"), (2, -.6, 4.8, 1.6, .75, "metal"), (9.8, 2.6, 12.4, 7.6, .9, "black"), (14, 9, 18, 10.6, .7, "metal"), (18, 5.8, 24, 11, .95, "black"), *TRIG],
 "hunting": [(-16, 9.8, 3, 10.9, .5, "metal"), (-16, 9.5, -14.6, 11.2, .65, "black"), (-8, 8, 4, 9.8, 1, "wood"), (3, 9.2, 13, 11.4, .9, "dark"), (4, 7.4, 14, 9.2, 1.05, "wood"), (13, 6.4, 17, 9.2, .9, "wood"), (17, 4.8, 25, 9.6, 1, "wood"), (25, 4.6, 25.8, 9.8, 1.05, "black"), (5, 5.8, 8, 7.4, .7, "dark"), (11, 9.8, 11.8, 10.6, 2.1, "light"), (-8.6, 8.2, -8, 9.6, .8, "wood2"), *[(a + 1.2, b, c + 1.2, d, w, k) for a, b, c, d, w, k in TRIG]],
 "rocket": [(-14, 8.6, 22, 12.6, 2, "olive"), (-15.4, 8.2, -14, 13, 2.4, "dark"), (22, 8.2, 24, 13, 2.4, "dark"), (24, 9, 24.4, 12.2, 1.6, "black"), (-6, 8.4, -4.8, 12.8, 2.15, "black"), (12, 8.4, 13.2, 12.8, 2.15, "black"), (9.6, 2.8, 12.2, 8.6, .9, "black"), (-2, 4.4, .4, 8.6, .8, "black"), (14, 6.8, 19, 8.6, 1.2, "black"), (-17.4, 9.6, -15.4, 11.6, 1, "red"), (-19, 10.1, -17.4, 11.1, .5, "red"), *TRIG],
 "minigun": [(-14, 10.7, 4, 11.5, .4, "metal"), (-14, 7.9, 4, 8.7, .4, "metal"), (-14, 9.9, 4, 10.7, 1.4, "metal"), (-14, 8.7, 4, 9.5, 1.4, "metal"), (-13, 7.6, -11.6, 11.8, 1.9, "black"), (-4, 7.6, -3, 11.8, 1.9, "black"), (4, 7, 14, 12.4, 2.2, "dark"), (14, 7.6, 18, 11.8, 1.8, "olive"), (5, 2, 11, 7, 2.6, "olive"), (4.8, 5.4, 11.2, 6, 2.7, "dark"), (6, 12.4, 7, 15, .5, "black"), (12, 12.4, 13, 15, .5, "black"), (6, 15, 13, 16, .6, "black"), (18, 6.4, 20, 9.6, .8, "black"), (9, 9, 12, 10.6, 2.35, "brass")],
 "flamer": [(-14, 9.6, 4, 10.8, .6, "metal"), (-15.6, 9, -14, 11.4, .95, "black"), (-15.9, 9.7, -15.6, 10.7, .5, "red"), (-13, 8.4, -1, 9.2, .35, "brass"), (-8, 7.6, -4, 8.6, .8, "black"), (2, 7.6, 15, 11.8, 1.2, "dark"), (3, 2.2, 8.4, 7.6, 2.1, "red"), (2.8, 5, 8.6, 5.7, 2.2, "steel"), (9.8, 2.6, 12.4, 7.6, .9, "black"), (15, 8.2, 22, 10.6, .9, "metal"), (22, 6, 22.8, 11, 1, "black"), (4, 11.8, 12, 12.3, .6, "steel"), *TRIG],
 "railgun": [(-16, 10.9, 4, 12, .8, "steel"), (-16, 8.2, 4, 9.3, .8, "steel"), (-15, 9.5, 3, 10.7, .35, "glass"), (-16.6, 8, -15.4, 12.2, 1.05, "black"), (-10, 8, -8.8, 12.2, 1.1, "black"), (-3, 8, -1.8, 12.2, 1.1, "black"), (3, 7.4, 15, 12.2, 1.3, "dark"), (5, 8.6, 11, 10.4, 1.38, "glass"), (4, 4, 8.4, 7.4, 1.2, "metal"), (4.4, 4.6, 8, 6.6, 1.28, "glass"), (9.8, 2.6, 12.4, 7.4, .9, "black"), (15, 8, 24, 10.8, 1, "black"), (18, 5.4, 24, 8, 1, "black"), *TRIG],
 "lmg": [(-15, 9.4, 0, 10.8, .7, "metal"), (-16, 9.1, -15, 11.1, .9, "black"), (-9, 8, 1, 9.2, 1, "olive"), (0, 7.4, 15, 12, 1.4, "olive"), (2, 12, 11, 12.5, 1.1, "dark"), (1.6, 1.4, 7.4, 7.4, 2.1, "olive"), (1.4, 5.4, 7.6, 6, 2.2, "dark"), (9.8, 2.4, 12.4, 7.4, .95, "black"), (15, 7.8, 25, 10.8, 1, "black"), (19, 5.4, 25, 7.8, 1, "black"), (-13, 3, -12.4, 9.4, 1.6, "metal"), (4, 9.6, 8, 10.8, 1.5, "brass"), *TRIG],
}
# iron sights: where the front post and the rear notch stand (z, y of what they stand on) and how high the eye looks along them.
# The notch is two posts with a gap, so the front one shows between them
SIGHTS = dict(pistol=(2.8, 11, 11.8, 11, 12.1), magnum=(-1.4, 11.8, 12.6, 11.4, 12.8), smg=(.3, 11.4, 14.2, 11.4, 12.8), pump=(-11.2, 11.3, 12.8, 11.5, 12.7), auto_shotgun=(-10.3, 11.4, 12.4, 11.8, 13), rifle=(-5.3, 11.4, 12.4, 11.6, 13.1), hunting=(-15.2, 11.2, 12.2, 11.4, 12.7), lmg=(-2.6, 10.8, 13.4, 12, 13.5),
              rocket=(-4, 12.6, 11, 12.6, 14.6), minigun=(-12.3, 11.8, 7, 16, 17.6), flamer=(-12, 10.8, 13, 11.8, 13.2), railgun=(-14, 12, 13.4, 12.2, 13.6))
def sights(g):
    a, ya, b, yb, s = SIGHTS[g]
    return [(a - .25, ya, a + .25, s, .16, "red" if g in ("magnum", "auto_shotgun", "railgun") else "light"), (b - .35, yb, b + .35, s - .5, .95, "black"), *[(b - .35, s - .5, b + .35, s + .05, .22, "black", x) for x in (-.73, .73)]]
BODY = SHAPES; SHAPES = {g: b + sights(g) for g, b in BODY.items()}
MOUNT = dict(pistol=(9, 11), magnum=(8, 11.6), smg=(9, 11.4), pump=(9, 11.5), auto_shotgun=(8.5, 11.8), rifle=(8, 11.6), hunting=(8, 11.4), lmg=(7, 12.5))   # where a scope sits (z, y)
RAIL = dict(pistol=(4, 7.4), magnum=(3, 7.6), smg=(4.6, 7.6), pump=(-8.4, 8.5), auto_shotgun=(-8, 7.8), rifle=(-3.4, 8.2), hunting=(-5.4, 8), lmg=(-5.4, 8))      # what hangs under the barrel (middle z, top y)
MUZZLE = dict(pistol=(1.6, 9.8), magnum=(-2.4, 10.2), smg=(-2.6, 9.7), pump=(-12, 10.65), auto_shotgun=(-11, 10.65), rifle=(-14.4, 9.95), hunting=(-16, 10.35), lmg=(-16, 10.1))
def part_shape(k, z, y):
    P = {"silencer": [(-7.4, -1.05, 0, 1.05, 1.05, "black"), (-7.6, -.6, -7.4, .6, .6, "dark"), (-1.2, -1.15, -.6, 1.15, 1.15, "metal"), (-6.6, -1.12, -6.2, 1.12, 1.12, "dark")],
         "choke": [(-2.6, -1, 0, 1, 1, "steel"), (-2.9, -1.15, -2.2, 1.15, 1.15, "black"), (-1, -1.1, -.6, 1.1, 1.1, "dark")],
         "long_barrel": [(-8, -.55, 0, .55, .55, "metal"), (-8.6, -.9, -7.4, .9, .9, "black"), (-1.2, -.9, 0, .9, .9, "dark"), (-7.9, .55, -7.5, 1.3, .25, "light")],
         "bayonet": [(-9, -1.9, -1, -.9, .22, "light"), (-10.4, -1.6, -9, -1, .15, "light"), (-1, -2.4, -.2, 0, .5, "dark"), (-.2, -2, 3, -1, .45, "black"), (-1.4, -.2, .2, .9, .9, "dark")],
         "quick_mag": [(-1.3, 0, 1.3, 8, .8, "metal"), (-1.5, 6.6, 1.5, 7.8, .95, "red"), (-1, 8, 1, 8.8, .4, "brass"), (-1.7, -1.4, 1.7, 0, 1, "red"), (-.7, -2.6, .7, -1.4, .5, "red")],
         "shell_holder": [(-6, -1.4, 6, 1.6, .5, "wood2"), *[(x, -2.4, x + 1.6, 2.2, .8, "red") for x in (-5.4, -3.1, -.8, 1.5, 3.8)], *[(x, -3.2, x + 1.6, -2.4, .85, "brass") for x in (-5.4, -3.1, -.8, 1.5, 3.8)]],
         "foregrip": [(-1.6, -.5, 1.6, 0, .6, "dark"), (-.9, -4.6, .9, -.5, .7, "black"), (-1.1, -5.2, 1.1, -4.6, .8, "dark")],
         "bipod": [(-1.4, -.6, 1.4, 0, .8, "dark"), (-4.6, -5.8, -3.6, -.6, 1.5, "metal"), (-3.6, -2.4, -1, -1.2, 1.2, "metal"), (-5, -6.3, -3.2, -5.8, 1.7, "black")],
         "rapid_trigger": [(-4, 2, 4, 3, .6, "metal"), (-1, -3, .4, 2, .4, "red"), (-2.2, -3.6, -.4, -2.6, .4, "red"), (2, -1, 3.4, 2, .5, "steel"), (-3.4, 3, 3.4, 4.6, .8, "dark")],
         "lucky_charm": [(-.4, 2.6, .4, 5.4, .2, "steel"), (-1.8, -.4, 1.8, 2.6, .6, "brass"), (-1.1, -1.4, 1.1, -.4, .5, "brass"), (-1.2, .8, -.4, 1.6, .7, "black"), (.4, .8, 1.2, 1.6, .7, "black"), (-.8, -1.2, .8, -.8, .6, "black")],
         "flashlight": [(-1.2, -.5, 1.2, 0, .5, "dark"), (-2.6, -2.1, 2.4, -.5, .8, "black"), (-3.8, -2.4, -2.6, -.2, 1.1, "dark"), (-3.9, -2.1, -3.8, -.5, .8, "light")],
         "laser": [(-1.4, -.5, 1.4, 0, .5, "dark"), (-2.2, -1.7, 2, -.5, .7, "black"), (-2.4, -1.4, -2.2, -.8, .3, "red"), (-.8, -1.75, .6, -.45, .75, "metal")],
         "launcher": [(-3, -.5, 3, 0, .7, "dark"), (-6.4, -3.1, 1.6, -.5, 1.3, "metal"), (-6.8, -3.3, -6.2, -.3, 1.45, "black"), (1.6, -2.9, 4.6, -.6, 1.15, "olive"), (2.4, -4.6, 3, -2.9, .3, "steel"), (-6.85, -2.5, -6.75, -1.1, .7, "black")],
         "ext_mag": [(-1.4, 0, 1.4, 9, .8, "metal"), (-1.6, 9, 1.6, 9.8, .9, "black"), (-1, 9.8, 1, 10.6, .4, "brass"), (-1.7, -.8, 1.7, 0, 1, "black"), (-1.45, 3, 1.45, 3.6, .85, "dark"), (-1.45, 6, 1.45, 6.6, .85, "dark")]}[k]
    return [(z + a, y + b, z + c, y + d, w, q) for a, b, c, d, w, q in P]
def scope_shape(s, z, y):
    P = {"red_dot": [(-1.6, 0, 1.6, .6, .8, "black"), (-.8, .6, -.4, .9, 1.1, "black"), *[(-.9, .9, .1, 3.1, .12, "black", x) for x in (-.98, .98)], (-.9, 3.1, .1, 3.35, 1.1, "black"), (-.5, 1.89, -.42, 2.11, .11, "red")],
         "compact": [(-2, 0, 2.4, .7, .7, "dark"), (-2.6, .7, 2.8, 2.5, .85, "black"), (-3.4, .5, -2.6, 2.7, 1, "black"), (2.8, .6, 3.4, 2.6, .95, "black"), (-.4, 2.5, .8, 3, .4, "metal"), (-1.4, 1.2, -.4, 2, 1.05, "brass"), (-3.45, .9, -3.3, 2.3, .7, "glass"), (3.3, 1, 3.45, 2.2, .65, "glass")],
         "scope": [(-2.4, 0, -1.6, .8, .6, "dark"), (1.6, 0, 2.4, .8, .6, "dark"), (-3.4, .8, 3.6, 2.2, .7, "black"), (-5, .5, -3.4, 2.5, 1, "black"), (3.6, .6, 5, 2.4, .9, "black"), (-.6, 2.2, .6, 2.9, .5, "metal"), (-.6, 1.1, .6, 1.9, 1.2, "metal"), (-5.05, .8, -4.9, 2.2, .7, "glass"), (4.9, .9, 5.05, 2.1, .6, "glass")],
         "sniper4": [(-2.8, 0, -2, .8, .6, "dark"), (2, 0, 2.8, .8, .6, "dark"), (-4, .8, 4.2, 2.3, .72, "black"), (-6.2, .4, -4, 2.7, 1.1, "black"), (4.2, .6, 5.8, 2.5, .95, "black"), (-.7, 2.3, .7, 3.1, .6, "metal"), (-.7, 1.1, .7, 2, 1.35, "metal"), (-6.25, .7, -6.1, 2.4, .8, "glass"), (5.7, .9, 5.85, 2.2, .65, "glass")],
         "sniper12": [(-3.6, 0, -2.6, 1, .7, "dark"), (2.4, 0, 3.4, 1, .7, "dark"), (-5.4, 1, 5.2, 2.5, .8, "black"), (-9.4, .3, -5.4, 3.2, 1.45, "black"), (-10.4, .2, -9.4, 3.3, 1.55, "dark"), (5.2, .6, 7.6, 2.9, 1.15, "black"), (-1, 2.5, 1, 3.8, .85, "metal"), (-.9, 1.1, .9, 2.3, 1.7, "metal"), (-10.45, .5, -10.3, 3, 1.2, "glass"), (7.5, .9, 7.65, 2.6, .85, "glass"), (-5, 1.1, -4.6, 2.4, .85, "red"), (3.6, 1.1, 4, 2.4, .85, "red")],
         "sniper": [(-3, 0, -2.2, .9, .6, "dark"), (2.2, 0, 3, .9, .6, "dark"), (-4.6, .9, 4.6, 2.4, .75, "black"), (-7.6, .4, -4.6, 2.9, 1.25, "black"), (4.6, .6, 6.6, 2.7, 1.05, "black"), (-.8, 2.4, .8, 3.4, .7, "metal"), (-.8, 1.1, .8, 2.2, 1.5, "metal"), (-7.65, .7, -7.5, 2.6, .95, "glass"), (6.5, .9, 6.65, 2.4, .75, "glass"), (-4.2, 1, -3.8, 2.3, .8, "brass")]}[s]
    return [(z + a, y + b, z + c, y + d, *q) for a, b, c, d, *q in P]
# what comes out while reloading: boxes of the gun that move, and `more` = parts of them that sit inside where nobody sees them until they move.
# `way` = where it goes (y, z). Shotguns take a shell from below
CLIPS = dict(
    pistol=dict(own=[(9.1, 2, 12.7, 2.6, 1, "dark")], more=[(9.8, 2.4, 12, 7.2, .7, "metal"), (10, 7.2, 11.8, 7.6, .35, "brass")]), magnum=dict(own=[(9.3, 1.5, 13.6, 2, 1.1, "metal")], more=[(10, 1.8, 12.9, 7.4, .8, "metal"), (10.2, 7.4, 12.6, 7.9, .4, "brass")]),
    smg=dict(own=[(9.8, -3.4, 12, 2.6, .8, "metal")], more=[(9.8, 2.6, 12, 7.2, .8, "metal")], down=17), rifle=dict(own=[(3.4, 4.4, 6.2, 7.6, .75, "metal"), (2.8, 1.6, 5.6, 4.4, .75, "metal"), (2, -.6, 4.8, 1.6, .75, "metal")]),
    hunting=dict(own=[(5, 5.8, 8, 7.4, .7, "dark")], more=[(5.2, 7.4, 7.8, 9, .6, "metal"), (5.4, 9, 7.6, 9.4, .3, "brass")], down=11), lmg=dict(own=[(1.6, 1.4, 7.4, 7.4, 2.1, "olive"), (1.4, 5.4, 7.6, 6, 2.2, "dark")], more=[(4, 7.4, 6, 9, .9, "brass")]),
    pump=dict(own=[], more=[(5.2, 8.2, 7.8, 9.7, .72, "red"), (7.8, 8.1, 8.8, 9.8, .78, "brass")], down=6), auto_shotgun=dict(own=[], more=[(3.6, 8.2, 6.2, 9.7, .72, "red"), (6.2, 8.1, 7.2, 9.8, .78, "brass")], down=6),
    rocket=dict(own=[(-17.4, 9.6, -15.4, 11.6, 1, "red"), (-19, 10.1, -17.4, 11.1, .5, "red")], more=[(-15.4, 9.6, -9, 11.6, 1, "steel")], way=(0, -1), down=11), minigun=dict(own=[(5, 2, 11, 7, 2.6, "olive"), (4.8, 5.4, 11.2, 6, 2.7, "dark")], more=[(7, 7, 9, 8.4, .9, "brass")]),
    flamer=dict(own=[(3, 2.2, 8.4, 7.6, 2.1, "red"), (2.8, 5, 8.6, 5.7, 2.2, "steel")], more=[(5, 7.6, 6.4, 8.6, .5, "brass")]), railgun=dict(own=[(4, 4, 8.4, 7.4, 1.2, "metal"), (4.4, 4.6, 8, 6.6, 1.28, "glass")], more=[(5, 7.4, 7.4, 8.2, .8, "brass")]))
for _g, _c in CLIPS.items(): assert all(b in BODY[_g] for b in _c["own"]), _g
def clip(g): return CLIPS[g]["own"] + CLIPS[g].get("more", [])
def clip_way(g):
    """How far what comes out goes: (y, z)."""
    c = CLIPS[g]; y, z = c.get("way", (-1, 0)); d = c.get("down", 13); return y * d, z * d
def shape(g, s, m="none", u="none", clip=True):
    b = SHAPES[g] if s == "none" else [p for p in BODY[g] if p[1] < MOUNT[g][1] - .11 or p[3] < MOUNT[g][1] + .3] + scope_shape(s, *MOUNT[g])     # a scope replaces the sights
    if not clip: b = [p for p in b if p not in CLIPS[g]["own"]]
    return b + (part_shape(m, *MUZZLE[g]) if m != "none" else []) + (part_shape(u, *RAIL[g]) if u != "none" else [])
def eye(g, s="none"):
    """How high the line of sight is: along the iron sights, or through the middle of what sits on top."""
    return SIGHTS[g][4] if s == "none" else MOUNT[g][1] + dict(red_dot=2, compact=1.6, scope=1.5, sniper4=1.55, sniper=1.65, sniper12=1.75)[s]
# Guns that keep firing can do it three ways. It stands left of the hotbar, and sneaking while the aim button is held down picks the next one
MODES = ("AUTO", "BURST", "SINGLE")                      # one hit starts it and the next one stops it, three shots for every hit, one shot for every hit
BURST = dict(shots=3, rest=4)                            # rest = ticks before the next burst
EARLY = 20                                               # ticks: a press that comes at most this much too soon still fires, as soon as the gun is ready
HOLD = 7                                                 # ticks: on Bedrock a button that is held down tells so every 4 or so. After this many without a word it was let go
SWITCH = [g for g, d in GUNS.items() if d["auto"] and not d["own"]]
GLASS = ("sniper", "sniper12")                            # on Java these are a spyglass: hold use to look, let go to fire. Nothing else zooms that far there
RARE = ("sniper", "sniper12")                             # scopes nobody can build
RAISE = 4                                                # ticks until a gun is up at the eyes
LENS = ("compact", "scope", "sniper4", "sniper", "sniper12")                    # looking through these fills the screen, and the gun is out of sight
def cubes(boxes):
    """The boxes with both sides: (x0, y0, z0, x1, y1, z1, colour), the middle of the gun at x 0."""
    return [(x - w, b, a, x + w, d, c, k) for a, b, c, d, w, k, x in ((*p, 0)[:7] for p in boxes)]
def ends(g): return min(p[0] for p in SHAPES[g]), max(p[2] for p in SHAPES[g])

def palette():
    """One 32x32 texture: a 4x4 grid of shaded 8x8 swatches."""
    im = Image.new("RGBA", (32, 32)); r = np.random.default_rng(3)
    for i, c in enumerate(PAL.values()):
        for x in range(8):
            for y in range(8):
                k = 1.12 if y == 0 else .86 if y == 7 else 1; n = int(r.integers(-4, 5))
                im.putpixel((i % 4 * 8 + x, i // 4 * 8 + y), tuple(max(0, min(255, int(v * k) + n)) for v in c) + (255,))
    return im
def swatch(c): i = list(PAL).index(c); return i % 4 * 8, i // 4 * 8        # pixel corner of an 8x8 swatch
def side(boxes, size=32, up=8):
    """Side view as an icon, muzzle to the left and tilted up."""
    z0, z1 = min(b[0] for b in boxes), max(b[2] for b in boxes); y0, y1 = min(b[1] for b in boxes), max(b[3] for b in boxes); W = max(z1 - z0, (y1 - y0) * 1.1) + 1; S = size * up; k = S / W
    im = np.zeros((S, S, 4), np.uint8); oy, oz = (y0 + y1) / 2 + W / 2, (z0 + z1) / 2 - W / 2
    for a, b, c, d, w, col in sorted((b[:6] for b in boxes), key=lambda b: b[4]):
        X0, X1, Y0, Y1 = (int(round(v)) for v in ((a - oz) * k, (c - oz) * k, (oy - d) * k, (oy - b) * k)); X1, Y1 = max(X1, X0 + up), max(Y1, Y0 + up); base = np.array(PAL[col]); im[Y0:Y1, X0:X1] = [*base, 255]
        im[Y0:min(Y0 + up // 2 + 2, Y1), X0:X1] = [*np.minimum(255, base * 1.25 + 14).astype(int), 255]
    p = Image.fromarray(im).rotate(-28, Image.BICUBIC, expand=True); p = p.crop(p.getbbox()); m = max(p.size); q = Image.new("RGBA", (m, m)); q.paste(p, ((m - p.width) // 2, (m - p.height) // 2)); q = q.resize((size - 2, size - 2), Image.LANCZOS); o = Image.new("RGBA", (size, size)); o.paste(q, (1, 1))
    a = np.array(o); a[..., 3] = np.where(a[..., 3] > 95, 255, 0); s = a[..., 3] > 0; e = np.zeros_like(s); e[1:] |= s[:-1]; e[:-1] |= s[1:]; e[:, 1:] |= s[:, :-1]; e[:, :-1] |= s[:, 1:]; a[e & ~s] = [14, 15, 18, 255]
    return Image.fromarray(a)

# ---- sounds, made from filtered noise. Nothing here may whistle: test_servers/wasteland/sounds.py measures it ----
SR = 44100
def lp(x, f):                                         # one-pole low pass with a moving cutoff
    from scipy.signal import lfilter
    if np.isscalar(f): a = 1 - np.exp(-2 * np.pi * f / SR); return lfilter([a], [1, a - 1], x)
    out = np.zeros_like(x); s = 0.
    for i, (v, c) in enumerate(zip(x, 1 - np.exp(-2 * np.pi * f / SR))): s += c * (v - s); out[i] = s
    return out
def shot(seed, length, body, bright, thump, crack, tail):
    r = np.random.default_rng(seed); n = int(SR * length); t = np.arange(n) / SR
    x = lp(r.normal(size=n), 250 + bright * np.exp(-t / (body * .8))) * np.exp(-t / body) * 3
    x += np.sin(2 * np.pi * (thump * t + 28 * (1 - np.exp(-t * 38)) / 38 * 4)) * np.exp(-t / (body * 1.5)) * .9
    x += (lambda c: (c - lp(c, 2500)) * np.exp(-t / .006) * crack)(r.normal(size=n))
    x += lp(r.normal(size=n), 700) * np.exp(-t / tail) * (1 - np.exp(-t / .03)) * .7
    for d, g in ((.043, .28), (.091, .17), (.16, .1)): k = int(d * SR); x[k:] += lp(x[:-k], 1400) * g
    x = np.tanh(x * 1.6); x *= np.minimum(1, (length - t) / .06); return x / np.abs(x).max() * .92
def clicks(seed, items, length):
    r = np.random.default_rng(seed); n = int(SR * length); x = np.zeros(n)
    for at, f, d, g in items:
        k = int(at * SR); m = min(n - k, int(SR * .16)); t = np.arange(m) / SR
        x[k:k+m] += (np.sin(2*np.pi*f*t) * .5 + np.sin(2*np.pi*f*2.73*t) * .35 + np.sin(2*np.pi*f*5.1*t) * .2 + r.normal(size=m) * .8 * np.exp(-t / .004)) * np.exp(-t / d) * g
    return x / np.abs(x).max() * .7
def soft(x, f): x = lp(lp(x, f), f); return x / np.abs(x).max() * .7
def sounds():
    return {"pistol": shot(1, .55, .035, 6500, 95, .9, .13), "magnum": shot(2, .95, .07, 5200, 62, 1.0, .26), "smg": shot(3, .38, .024, 7200, 118, .9, .08), "pump": shot(4, 1.0, .085, 4200, 52, .7, .27), "auto_shotgun": shot(5, .8, .068, 4800, 60, .8, .2),
        "rifle": shot(6, .6, .042, 7800, 78, 1.2, .16), "hunting": shot(7, 1.3, .075, 7000, 55, 1.5, .4), "lmg": shot(8, .55, .046, 5600, 68, 1.0, .14),
        "rocket": shot(18, 1.1, .16, 1600, 48, .5, .4), "minigun": shot(19, .3, .02, 8200, 104, 1.1, .06), "flamer": shot(20, .45, .2, 1500, 40, .05, .2) * .6, "railgun": shot(21, 1.2, .05, 9000, 150, 1.6, .35), "spin": clicks(22, [(i * .045, 300 + i * 40, .03, .5 + i * .04) for i in range(12)], .7),
        "dry": soft(clicks(9, [(0, 700, .016, 1)], .12), 1000), "reload_start": clicks(10, [(0, 900, .02, .8), (.12, 1500, .014, .6), (.17, 520, .03, .9)], .36), "reload_end": clicks(11, [(0, 700, .02, .9), (.16, 1300, .016, .8), (.24, 950, .022, 1)], .42),
        "silenced": shot(14, .22, .012, 2400, 140, .25, .02) * .5, "launch": shot(15, .5, .05, 900, 70, 1.4, .1), "blocked": clicks(16, [(0, 420, .05, 1), (.02, 980, .03, .5)], .2), "zap": soft(clicks(17, [(0, 640, .02, 1), (.03, 860, .015, .8), (.07, 520, .02, .6)], .16), 900), "shell": clicks(12, [(0, 1100, .014, .7), (.05, 640, .022, .9)], .2), "hit": soft(clicks(13, [(0, 430, .02, 1)], .1), 700)}
def write_sounds(folder, made=None):
    import io, os, soundfile as sf; os.makedirs(folder, exist_ok=True)
    for k, x in (made or sounds()).items():
        b = io.BytesIO(); sf.write(b, x.astype(np.float32), SR, format="OGG", subtype="VORBIS"); open(os.path.join(folder, k + ".ogg"), "wb").write(b.getvalue())

if __name__ == "__main__":
    import sys
    V = list(looks()); W = 15; sh = Image.new("RGBA", (W * 138, (len(V) + W - 1) // W * 138), (139, 139, 139, 255))
    for i, q in enumerate(V): im = side(shape(*q)).resize((128, 128), Image.NEAREST); sh.paste(im, (i % W * 138 + 5, i // W * 138 + 5), im)
    sh.save(sys.argv[1]); write_sounds(sys.argv[2])
