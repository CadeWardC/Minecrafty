"""Bandits and their camps, human souls, the bosses they summon and the zombie towers, shared by both editions: numbers, loot, skins and the two places."""
import random
from PIL import Image
M = "minecraft:"

# ---- bandits. damage in half hearts, wait in ticks between two shots, hit = chance in % (Java), tough = share of the damage that armor keeps off ----
BANDITS = {
    "bandit":    dict(name="Bandit", hp=30, speed=.28, damage=3, range=26, wait=(20, 40), hit=38, knock=0, gun="rifle", loot=[("soul", 45, 1, 1), ("ammo_rifle", 60, 4, 12), ("scrap", 60, 1, 3), ("bandage", 20, 1, 1), ("smg", 3, 1, 1)]),
    "swordsman": dict(name="Bandit Swordsman", hp=50, speed=.34, damage=7, range=0, tough=.45, knock=.5, melee=True, loot=[("soul", 60, 1, 1), ("steel", 60, 1, 3), ("scrap", 60, 2, 4), ("medkit", 12, 1, 1)]),
    "warlord":   dict(name="Bandit Warlord", hp=200, speed=.25, damage=4, range=30, wait=(10, 18), hit=45, tough=.35, knock=1, gun="lmg", loot=[("soul", 100, 3, 5), ("ammo_ap", 100, 16, 32), ("medkit", 100, 1, 2), ("steel", 100, 6, 12), ("lmg", 25, 1, 1), ("titanium", 60, 1, 3)]),
}
# their turret has no barrel to fill: it shoots people until somebody breaks it
GUNPOST = dict(name="Bandit Turret", hp=80, damage=1, range=28, wait=10, hit=50, loot=[("scrap", 100, 2, 5), ("steel", 70, 1, 3), ("ammo_pistol", 70, 8, 20), ("circuit", 20, 1, 1), ("turret", 12, 1, 1)])
SOULS = dict(raider=("soul", 15, 1, 1), heavy=("soul", 40, 1, 1))          # raiders have one too, now and then
# ---- the camp: wakes up when somebody comes this near, calls for help once this many are left, comes back after so many seconds ----
CAMP = dict(name="Bandit Camp", near=60, title=34, help=8, back=3600, xp=300, stash=2, reach=44)
# ---- the tower: how many zombies wait on each floor, in how many waves, and who may be among them besides walkers ----
TOWER = dict(name="Zombie Tower", floors=8, near=60, high=6, reach=16, xp=60, top=400, back=7200,
    levels=[dict(waves=(4, 4), kinds=["runner"]), dict(waves=(5, 4), kinds=["runner", "spitter"]), dict(waves=(5, 5), kinds=["runner", "sleeper", "roper"]), dict(waves=(5, 6), kinds=["riot", "spitter"]),
            dict(waves=(6, 6), kinds=["bomber", "runner", "screamer"]), dict(waves=(6, 6, 4), kinds=["riot", "roper", "spitter"]), dict(waves=(6, 6, 3), kinds=["tank", "runner", "roper"])])
KIND = 45                  # % of them that are not walkers

# ---- bosses. souls = what one costs at the Soul Altar, wait = half seconds between two moves, moves in the order they come ----
def B(name, souls, hp, speed, damage, scale, wait, moves, dig, tell, found, heart): return dict(name=name, souls=souls, hp=hp, speed=speed, damage=damage, scale=scale, wait=wait, moves=moves, dig=dig, tell=tell, found=found, heart=heart)
BOSSES = {   # found = % for a gun nobody can build, heart = % for a Dead Heart
    "butcher":  B("The Butcher", 3, 300, .25, 9, 1.75, 9, ("hook", "charge"), 8, "Throws a hook, pulls you in, then charges", 20, 35),
    "brood":    B("The Broodmother", 6, 400, .21, 8, 1.95, 8, ("births", "acid"), 8, "Never alone. Spits acid three ways", 35, 50),
    "jugger":   B("The Juggernaut", 10, 600, .21, 13, 2.2, 8, ("slam", "rocks", "charge"), 20, "Shakes the ground and throws half a house at you", 50, 70),
    "storm":    B("The Stormcaller", 15, 500, .27, 8, 1.8, 7, ("storm", "blink", "births"), 10, "Calls lightning down on you, then stands behind you", 70, 85),
    "overlord": B("The Overlord", 25, 800, .24, 15, 2.5, 6, ("slam", "storm", "hook", "births", "charge"), 30, "All of them in one. Bring everybody", 100, 100),
}
# every boss that was ever summoned makes the next one harder. more hp and damage in % per boss before it, up to so many
RANK = dict(hp=6, most=5, damage=6, top=16, tough=(4, 9), traits=(2, 5, 9), loot=3, extra=5)          # tough: from here on one and two levels of Resistance. traits: from here on it has one, two, three of them. loot: one more item for every so many
TRAITS = {"burning": ("Burning", "red"), "healing": ("Healing", "green"), "armored": ("Armored", "gray"), "fast": ("Fast", "yellow"), "poison": ("Poisonous", "dark_green"), "leader": ("Pack Leader", "gold")}
AURA = dict(range=3.2, fire=2, poison=60, heal=1, fast=25, pack=30)       # fire: half hearts a second next to it. heal: % a second. pack: seconds between two packs
MOVES = dict(charge=dict(low=4, high=22, windup=10, time=16, speed=.75, hit=2.3), slam=dict(low=0, high=9, windup=16, range=8, share=.8), births=dict(low=0, high=30, n=4, most=14), acid=dict(low=3, high=24), rocks=dict(low=5, high=30),
    storm=dict(low=0, high=34, windup=26, range=2.4, damage=9, n=4, spread=5), blink=dict(low=7, high=34), hook=dict(low=5, high=16))
HEART = dict(each=4, most=5)                                              # health for good, and how many of them count
ALTAR = dict(clear=6)                                                     # air it needs above it

# ---- what is in what they leave behind. A boss: some of this, plus what the numbers above say ----
G = lambda n: [("minigun", n, 1, 1), ("rocket", n, 1, 1), ("flamer", n, 1, 1), ("railgun", n, 1, 1)]
LOOT = {
    "bandit": [("soul", 16, 2, 4), ("rifle", 10, 1, 1), ("smg", 10, 1, 1), ("lmg", 8, 1, 1), ("sniper", 8, 1, 1), ("auto_shotgun", 8, 1, 1), ("ammo_rifle", 28, 32, 64), ("ammo_shell", 16, 16, 32), ("ammo_ap", 14, 16, 32), ("grenade", 14, 3, 6), ("medkit", 18, 1, 3), ("turret", 12, 1, 2), ("steel", 24, 12, 24), ("titanium", 12, 2, 4), ("fuel_can", 16, 2, 4), ("circuit", 12, 1, 3), ("engine", 10, 1, 1)],
    "tower": [("ammo_rifle", 26, 16, 32), ("ammo_pistol", 22, 16, 40), ("ammo_shell", 18, 10, 20), ("ammo_fire", 12, 10, 20), ("ammo_ap", 10, 10, 20), ("bandage", 22, 2, 5), ("medkit", 16, 1, 2), ("painkillers", 10, 1, 1), ("adrenaline", 8, 1, 1), ("grenade", 12, 2, 4), ("pipe_bomb", 12, 1, 3), ("steel", 20, 6, 14), ("circuit", 10, 1, 2), ("repair_kit", 10, 1, 1), ("scope", 5, 1, 1), ("smg", 6, 1, 1), ("pump", 6, 1, 1), ("soul", 6, 1, 1)],
    "tower_top": [("titanium", 26, 4, 8), ("steel", 26, 20, 40), ("uranium", 12, 1, 3), ("soul", 24, 2, 4), ("ammo_ap", 22, 24, 48), ("ammo_rocket", 14, 2, 4), ("medkit", 18, 2, 3), ("adrenaline", 14, 1, 3), ("turbine", 6, 1, 1), ("v8", 8, 1, 1), ("motor", 12, 1, 3), ("sniper12", 10, 1, 1), ("lmg", 12, 1, 1), *G(3)],
    "boss": [("titanium", 24, 2, 5), ("steel", 24, 16, 32), ("uranium", 10, 1, 2), ("soul", 16, 1, 3), ("ammo_ap", 20, 24, 40), ("ammo_fire", 16, 20, 40), ("ammo_shock", 16, 20, 40), ("ammo_rocket", 12, 2, 4), ("medkit", 18, 1, 3), ("adrenaline", 12, 1, 2), ("motor", 10, 1, 2), ("transformer", 10, 1, 2), ("v8", 5, 1, 1), ("turbine", 4, 1, 1), (M+"diamond", 14, 2, 6), (M+"golden_apple", 12, 1, 3)],
    "heart": [("dead_heart", 1, 1, 1)],
    "boss_gun": [("minigun", 25, 1, 1), ("rocket", 25, 1, 1), ("flamer", 25, 1, 1), ("railgun", 25, 1, 1)]}
ROLLS = dict(bandit=(9, 12), tower=(3, 5), tower_top=(10, 13), boss=(4, 5), boss_one=(1, 1), heart=(1, 1), boss_gun=(1, 1)); LOOT["boss_one"] = LOOT["boss"]
BOSS_XP = 400               # Gunplay for everybody who is near, times the souls it cost over three

# ---------------------------------------------------------------- skins, in the 64x32 layout
LOOK = {"bandit": ((190, 142, 110), (86, 62, 42), (66, 60, 54), (30, 26, 26)), "swordsman": ((176, 130, 100), (84, 88, 96), (54, 50, 50), (28, 26, 28)), "warlord": ((168, 122, 92), (112, 26, 28), (36, 34, 38), (24, 22, 24))}
def dress(k, im, fill, dark, side):
    """The rest of a bandit, on top of what people.skin() paints for everybody."""
    if k == "bandit":                                                         # a black bandana with teeth, a leather coat, belts across the chest
        for f in side: fill("head", f, 5, 8, (30, 28, 30))
        for x in (2, 4): fill("head", "front", 6, 7, (222, 218, 206), x, x + 1, 2)
        fill("head", "top", 0, 8, (96, 34, 28)); [fill("head", f, 0, 2, (104, 36, 30)) for f in side]
        for i in range(8): fill("body", "front", 1 + i, 3 + i, (44, 34, 26), i, i + 1); fill("body", "back", 1 + i, 3 + i, (44, 34, 26), 7 - i, 8 - i)
        for f in side: fill("arm", f, 0, 3, (62, 60, 60)); fill("leg", f, 4, 6, (44, 40, 38))
    if k == "swordsman":                                                      # plates all over, bolted from road signs, and a welding mask
        for f in side: fill("head", f, 0, 8, (92, 96, 104)); fill("arm", f, 0, 4, (112, 116, 124)); fill("arm", f, 6, 9, (92, 96, 104)); fill("leg", f, 0, 4, (92, 96, 104)); fill("leg", f, 5, 9, (112, 116, 124))
        fill("head", "top", 0, 8, (104, 108, 116)); fill("head", "front", 3, 5, (20, 20, 24), 1, 7, 2); fill("body", "front", 1, 9, (122, 126, 134), 1, 7); fill("body", "back", 1, 9, (112, 116, 124), 1, 7)
        for i in range(6): fill("body", "front", 2 + i, 3 + i, (232, 176, 40), 1 + i, 2 + i, 3)
    if k == "warlord":                                                        # a red coat with gold, a skull for a face
        fill("head", "front", 0, 8, (214, 208, 192)); [fill("head", "front", 3, 5, (24, 18, 20), x, x + 2, 2) for x in (1, 5)]; fill("head", "front", 5, 6, (60, 50, 48), 3, 5, 2)
        for x in range(1, 7, 2): fill("head", "front", 7, 8, (60, 50, 48), x, x + 1, 2)
        for f in ("back", "left", "right"): fill("head", f, 0, 4, (30, 28, 32))
        fill("head", "top", 0, 8, (30, 28, 32))
        for f in side: fill("arm", f, 0, 2, (222, 176, 60)); fill("body", f, 0, 1, (222, 176, 60)); fill("leg", f, 0, 4, dark((112, 26, 28)))
        for x in (0, 3, 4, 7): fill("body", "front", 1, 10, (222, 176, 60) if x in (0, 7) else (44, 40, 44), x, x + 1)

BOSS_SKIN = {   # skin, shirt, trousers, eyes
    "butcher": ((186, 140, 122), (214, 206, 192), (62, 48, 44), (250, 60, 40)), "brood": ((126, 160, 84), (86, 104, 58), (70, 64, 44), (232, 255, 90)), "jugger": ((112, 104, 100), (76, 80, 88), (52, 54, 60), (255, 130, 30)),
    "storm": ((108, 124, 164), (38, 44, 78), (28, 32, 58), (140, 240, 255)), "overlord": ((66, 40, 48), (28, 22, 28), (22, 18, 24), (255, 40, 60))}
def boss_skin(k, faces):
    r = random.Random("boss" + k); S, A, L, E = BOSS_SKIN[k]; im = Image.new("RGBA", (64, 32)); px = im.load(); side = ("front", "back", "left", "right")
    def fill(p, f, y0, y1, c, x0=0, x1=99, j=9):
        u, v, w, h = faces(p)[f]
        for y in range(y0, min(y1, h)):
            for x in range(x0, min(x1, w)): n = r.randint(-j, j); px[u + x, v + y] = tuple(max(0, min(255, q + n)) for q in c) + (255,)
    dim = lambda c, s: tuple(int(q * s) for q in c)
    for p, c in (("head", S), ("body", A), ("arm", S), ("leg", L)):
        for f in faces(p): fill(p, f, 0, 99, dim(c, .8) if f in ("bottom", "back") else c)
    for f in side: fill("leg", f, 10, 12, (30, 26, 26))
    for x in (1, 5): fill("head", "front", 3, 5, dim(S, .4), x, x + 2, 3); fill("head", "front", 4, 5, E, x, x + 2, 0)
    fill("head", "front", 6, 8, (60, 12, 16), 1, 7, 4)
    for x in (1, 3, 5): fill("head", "front", 6, 7, (222, 214, 190), x, x + 1, 4)
    if k == "butcher":                                                        # an apron that was white once
        for f in side: fill("arm", f, 7, 12, (132, 28, 26)); fill("leg", f, 0, 4, (206, 198, 184) if f == "front" else L)
        for _ in range(34): x, y = r.randrange(8), r.randrange(12); fill("body", "front", y, y + r.randint(1, 3), (138, 24, 24), x, x + 1)
        for f in ("back", "left", "right"): fill("body", f, 0, 12, (74, 52, 46)); fill("head", f, 0, 3, (206, 198, 184))
        fill("head", "front", 0, 2, (206, 198, 184)); fill("head", "top", 0, 8, (214, 206, 192)); fill("body", "back", 6, 7, (206, 198, 184))
    if k == "brood":                                                          # egg sacks all over, and something that drips
        for p in ("body", "arm", "leg"):
            for f in side:
                for _ in range(5 if p == "body" else 3): x, y = r.randrange(faces(p)[f][2]), r.randrange(10); fill(p, f, y, y + 2, (226, 230, 140), x, x + 2); fill(p, f, y, y + 1, (250, 255, 200), x, x + 1)
        for y in range(5, 8): fill("head", "front", y, y + 1, (190, 240, 60), 2, 6)
    if k == "jugger":                                                         # steel plates bolted on, hot in the cracks
        for f in side:
            fill("body", f, 1, 5, (128, 132, 142)); fill("body", f, 6, 10, (112, 116, 126)); fill("arm", f, 0, 5, (128, 132, 142)); fill("arm", f, 6, 10, (112, 116, 126)); fill("leg", f, 1, 8, (112, 116, 126)); fill("head", f, 0, 3, (128, 132, 142))
            for y in (5, 10): fill("body", f, y, y + 1, (255, 116, 30), j=30)
            fill("arm", f, 5, 6, (255, 116, 30), j=30)
        fill("head", "top", 0, 8, (128, 132, 142))
    if k == "storm":                                                          # a hood and a robe with lightning on it
        for f in ("back", "left", "right"): fill("head", f, 0, 8, (30, 34, 64))
        fill("head", "top", 0, 8, (30, 34, 64)); fill("head", "front", 0, 2, (30, 34, 64)); [fill("head", "front", 0, 8, (30, 34, 64), x, x + 1) for x in (0, 7)]
        for f in side:
            fill("arm", f, 0, 9, A); x = 2
            for y in range(12): x = max(0, min(faces("body")[f][2] - 1, x + r.choice((-1, 0, 1)))); fill("body", f, y, y + 1, (150, 236, 255), x, x + 1, 20); fill("leg", f, y, y + 1, (110, 190, 240), min(3, x), min(3, x) + 1, 20) if y < 9 and y % 2 else None
    if k == "overlord":                                                       # black, with a crown and burning veins
        for p in ("body", "arm", "leg", "head"):
            for f in side:
                x = r.randrange(faces(p)[f][2])
                for y in range(faces(p)[f][3]):
                    if p == "head" and f == "front": continue
                    x = max(0, min(faces(p)[f][2] - 1, x + r.choice((-1, 0, 1)))); fill(p, f, y, y + 1, (232, 40, 50), x, x + 1, 24)
        for f in side: [fill("head", f, 0, 2 if x % 2 else 1, (240, 190, 60), x, x + 1) for x in range(8)]; fill("arm", f, 0, 2, (240, 190, 60))
        fill("head", "top", 0, 8, (240, 190, 60)); fill("head", "top", 2, 6, S, 2, 6)
    return im

# ---------------------------------------------------------------- the camp
def camp(w, seed):
    """A fort made of logs and scrap: one gate, a tower in every corner, turrets on the wall, tents, and the warlord's hall at the back."""
    p = w.Piece(seed); E = 44; C = E // 2; r = p.r; logs = ["log_y"] * 5 + ["spruce_planks"]; mix = ["spruce_planks", "spruce_planks", "oak_planks", "dark_oak_planks"]
    for x in range(E + 1):
        for z in range(E + 1): p.set(x, 0, z, r.choices(["coarse_dirt", "gravel", "dirt", "tuff"], [60, 22, 10, 8])[0] if abs(x - C) > 2 or z > 30 else r.choice(("gravel", "gravel", "cobbled_deepslate")))
    for i in range(2, E - 1):                                                 # the wall, 5 high with a walk behind it
        for x, z in ((i, 2), (i, E - 2), (2, i), (E - 2, i)):
            for y in range(1, 6): p.set(x, y, z, "log_y" if y < 5 or i % 2 else "air")
        for x, z in ((i, 3), (i, E - 3), (3, i), (E - 3, i)):
            if 3 <= x <= E - 3 and 3 <= z <= E - 3: p.set(x, 3, z, "spruce_planks")
    for i in range(5, E - 4, 6):                                              # posts under the walk, and stakes in front of the wall
        for x, z in ((i, 3), (i, E - 3), (3, i), (E - 3, i)): p.fill((x, 1, z), (x, 2, z), "oak_fence")
        for x, z in ((i, 1), (i, E - 1), (1, i), (E - 1, i)):
            if abs(x - C) > 5 or z > 5: p.set(x, 1, z, "log_x" if x in (1, E - 1) else "log_z"); p.set(x + (1 if x < C else -1) * (z in (1, E - 1)), 1, z + (1 if z < C else -1) * (x in (1, E - 1)), "iron_bars")
    for x in range(C - 2, C + 3):                                             # the gate, half open
        for y in range(1, 6): p.set(x, y, 2, "air")
        p.set(x, 3, 3, "air"); p.set(x, 5, 2, "log_x"); p.set(x, 6, 2, "red_wool" if x % 2 else "black_wool")
    for y in (1, 2, 3, 4): p.set(C - 2, y, 2, "iron_bars"); p.set(C + 2, y, 2, "iron_bars")
    for x in (C - 4, C + 4): p.fill((x, 1, 7), (x, 2, 7), "hay"); p.fill((x - 1, 1, 7), (x + 1, 1, 7), "hay"); p.spot(x, 1, 9, "bandit")      # cover, for them and for you
    for x, z in ((8, 3), (E - 8, 3), (3, 24), (E - 3, 24)):                   # up to the walk
        for y in (1, 2, 3): a, b = {3: (x, z + 1)}.get(z, (x + (1 if x == 3 else -1), z)); p.set(a, y, b, "ladder_south" if z == 3 else "ladder_east" if x == 3 else "ladder_west")
        p.fill((x, 1, z), (x, 2, z), "spruce_planks")
    for x0 in (3, E - 7):                                                     # towers with a turret on the roof and somebody under it
        for z0 in (3, E - 7):
            for x in (x0, x0 + 4):
                for z in (z0, z0 + 4): p.fill((x, 1, z), (x, 10, z), "log_y")
            p.fill((x0, 7, z0), (x0 + 4, 7, z0 + 4), "spruce_planks"); p.fill((x0, 11, z0), (x0 + 4, 11, z0 + 4), "spruce_planks")
            for i in range(5):
                for x, z in ((x0 + i, z0), (x0 + i, z0 + 4), (x0, z0 + i), (x0 + 4, z0 + i)):
                    if p.get(x, 8, z) in (None, "air"): p.set(x, 8, z, "oak_fence")
            mx, mz = x0 + 2, z0 + 2; p.set(mx, 7, mz, "air")
            for y in range(1, 8): p.set(mx, y, mz + 1, "spruce_planks"); p.set(mx, y, mz, "ladder_north")
            p.spot(x0 + 1, 8, z0 + 1, "bandit"); p.spot(x0 + 3, 8, z0 + 1, "bandit"); p.spot(mx, 12, mz, "gunpost")
    for x in (C - 6, C + 6):                                                  # two more next to the gate, behind sandbags
        p.fill((x - 1, 1, 11), (x + 1, 1, 13), "sandstone"); p.fill((x, 1, 12), (x, 1, 12), "smooth_stone"); p.spot(x, 2, 12, "gunpost")
    def tent(x0, z0, cloth, who):
        for z in range(z0, z0 + 6):
            for i in range(3): p.set(x0 + i, 1 + i, z, cloth); p.set(x0 + 6 - i, 1 + i, z, cloth)
            p.set(x0 + 3, 4, z, cloth)
        for z in (z0 + 1, z0 + 3): p.set(x0 + 2, 1, z, "hay")
        p.loot(x0 + 4, 1, z0 + 4, "military"); p.spot(x0 + 3, 1, z0 + 2, who); p.spot(x0 + 3, 1, z0 - 2, "swordsman")
    tent(6, 16, "gray_wool", "bandit"); tent(E - 12, 16, "green_wool", "swordsman"); tent(6, 28, "black_wool", "swordsman"); tent(E - 12, 28, "gray_wool", "bandit")
    p.set(C, 1, 20, "fire")                                                   # the fire, with cars around it that will never drive again
    for x, z, d in ((C - 3, 20, "west"), (C + 3, 20, "east"), (C, 17, "north"), (C, 23, "south")): p.set(x, 1, z, "log_x" if d in ("north", "south") else "log_z")
    p.spot(C - 2, 1, 22, "bandit"); p.spot(C + 2, 1, 18, "swordsman")
    H = (C - 7, 31, C + 7, 40)                                                # the hall: two doors, windows to shoot out of, the stash behind iron
    p.fill((H[0], 0, H[1]), (H[2], 0, H[3]), "dark_oak_planks"); p.shell((H[0], 1, H[1]), (H[2], 5, H[3]), mix); p.fill((H[0] + 1, 1, H[1] + 1), (H[2] - 1, 5, H[3] - 1), "air")
    for z in range(H[1] - 1, H[3] + 2): p.fill((H[0] - 1, 6, z), (H[2] + 1, 6, z), "spruce_planks")
    p.fill((H[0], 7, H[1]), (H[2], 7, H[3]), "dark_oak_planks"); p.spot(C - 4, 8, 34, "gunpost"); p.spot(C + 4, 8, 34, "gunpost")
    for x in (C - 1, C, C + 1): p.fill((x, 1, H[1]), (x, 3, H[1]), "air")
    for x in (C - 5, C - 3, C + 3, C + 5): p.set(x, 2, H[1], "iron_bars")
    for z in (34, 37): p.set(H[0], 2, z, "iron_bars"); p.set(H[2], 2, z, "iron_bars")
    for x in (C - 6, C + 6): p.set(x, 5, 32, "lantern_up"); p.set(x, 5, 39, "lantern_up")
    p.fill((C - 6, 1, 36), (C - 4, 1, 36), "barrel_empty"); p.fill((C + 4, 1, 33), (C + 5, 1, 33), "hay"); p.loot(C - 6, 1, 39, "police"); p.loot(C + 6, 1, 39, "medical")
    p.set(C, 1, 38, "red_wool"); p.set(C, 2, 39, "red_wool"); p.set(C, 1, 39, "red_wool"); p.set(C - 1, 1, 39, "gold_block"); p.set(C + 1, 1, 39, "gold_block")
    p.spot(C, 1, 36, "warlord"); p.spot(C - 3, 1, 33, "swordsman"); p.spot(C + 3, 1, 35, "swordsman"); p.spot(C - 2, 1, 38, "stash"); p.spot(C + 2, 1, 38, "stash")
    for x in (10, E - 10): p.fill((x, 1, 38), (x + 1, 2, 39), "iron_block" if x < C else "coal_block"); p.spot(x, 1, 41, "gunhelp")
    for x, z in ((C - 5, 0), (C, 0), (C + 5, 0)): p.spot(x, 1, z, "gunhelp")
    for z in (12, 33): p.spot(3 if z == 12 else E - 3, 4, z, "bandit")
    p.fill((C, 8, 38), (C, 15, 38), "log_y")                                  # a flag to see from far off
    for i in range(4): p.fill((C + 1 + i, 13, 38), (C + 1 + i, 15, 38), "black_wool" if i % 2 else "red_wool")
    p.spot(C, 4, 27, "bandit_camp"); return w.done(p)

# ---------------------------------------------------------------- the tower
S = 6                                                                         # blocks from one floor to the next
def tower(w, seed):
    """Eight floors around a shaft. The stairs up are shut by bars until the floor is empty. Whatever is on the roof is worse."""
    p = w.Piece(seed); N = 23; a, b = 2, 20; F = TOWER["floors"]; r = p.r; w_ = ["gray_concrete"] * 9 + ["cobbled_deepslate"] * 2 + ["tuff"]
    for x in range(N):
        for z in range(N): p.set(x, 0, z, r.choice(("coarse_dirt", "gravel", "tuff", "coarse_dirt")))
    for f in range(F):
        y = f * S; roof = f == F - 1
        p.fill((a, y, a), (b, y, b), ["smooth_stone", "gray_concrete", "cobbled_deepslate"] if f else "smooth_stone")
        for i in range(a, b + 1):                                             # a dark band around every storey
            for x, z in ((i, a), (i, b), (a, i), (b, i)): p.set(x, y, z, "polished_blackstone")
        if roof: break
        p.shell((a, y + 1, a), (b, y + S - 1, b), w_); p.fill((a + 1, y + 1, a + 1), (b - 1, y + S - 1, b - 1), "air")
        for i in range(a + 3, b - 2, 4):                                      # windows
            for x, z in ((i, a), (i, b), (a, i), (b, i)):
                for h in (2, 3): p.set(x, y + h, z, "iron_bars" if r.random() < .75 else "air")
        for x in (a, b):                                                      # corners that go all the way up
            for z in (a, b): p.fill((x, y + 1, z), (x, y + S, z), "basalt")
        for i in (7, 15):
            for j in (7, 15): p.fill((i, y + 1, j), (i, y + S - 1, j), "polished_blackstone"); p.set(i, y + 4, j - 1, "air")
        p.set(11, y + S - 1, 11, "lantern_up"); p.set(7, y + S - 1, 11, "lantern_up"); p.set(15, y + S - 1, 11, "lantern_up")
        for _ in range(9):
            x, z = r.randint(a + 2, b - 2), r.randint(a + 2, b - 2)
            if p.get(x, y + 1, z) == "air" and not (z < 6 or z > 16): p.set(x, y + 1, z, r.choice(("cobweb", "hay", "iron_bars", "slab", "bookshelf", "cobble_slab", "red_wool")))
    for x in (10, 11, 12): p.fill((x, 1, a), (x, 3, a), "air")                # the way in, north
    for x in (9, 13): p.fill((x, 1, a - 1), (x, 4, a - 1), "polished_blackstone"); p.set(x, 5, a - 1, "lantern")
    p.fill((9, 4, a - 1), (13, 4, a - 1), "polished_blackstone")
    for f in range(F - 1):                                                    # stairs along the west wall going up, and along the east wall on the next floor
        y = f * S; east = f % 2; sx = b - 2 if east else a + 1; up = "south"
        p.fill((sx, y + S, 8), (sx + 1, y + S, 13), "air")
        for i in range(S):
            for x in (sx, sx + 1):
                p.set(x, y + 1 + i, 8 + i, "stone_brick_stairs_south")
                for h in range(1, 1 + i): p.set(x, y + h, 8 + i, "polished_blackstone")
        rim = sx + 2 if not east else sx - 1                                  # a wall between the stairs and the room, open only at the bottom, where the bars are
        for z in range(7, 15): p.fill((rim, y + 1, z), (rim, y + S - 1, z), "polished_blackstone")
        p.fill((sx, y + 1, 7), (sx + 1, y + S - 1, 7), "polished_blackstone"); p.fill((sx, y + 1, 7), (sx + 1, y + 3, 7), "reinforced_deepslate"); [p.spot(x, y + h, 7, "tower_door") for x in (sx, sx + 1) for h in (1, 2, 3)]
        for x in (sx, sx + 1): p.fill((x, y + 1, 14), (x, y + S - 1, 14), "polished_blackstone")
        # above the flight people get out at the south end, in a room of the next floor
        for x in (sx, sx + 1):
            for h in (1, 2, 3): p.set(x, y + S + h, 14, "air")
    for f in range(1, F - 1):
        y = f * S; east = (f - 1) % 2; sx = b - 2 if east else a + 1          # no pillar or wall on the hole they came up through
        for x in (sx, sx + 1):
            for z in range(8, 14):
                for h in (1, 2, 3): p.set(x, y + h, z, "air")
        rail = sx + 2 if not east else sx - 1
        for z in range(8, 13): p.set(rail, y + 1, z, "iron_bars")
    for f in range(F - 1):
        y = f * S
        for x, z in ((5, 4), (18, 4), (5, 18), (18, 18), (11, 18), (11, 5), (11, 9), (11, 14)):
            for h in (1, 2): p.set(x, y + h, z, "air")
            p.spot(x, y + 1, z, "tower_zombie")
        p.set(13, y + 1, 19, "air"); p.spot(13, y + 1, 19, "tower_loot")
    for x0, n in ((5, 16), (16, 11), (6, 9)):                                 # torn banners
        for x in (x0, x0 + 1):
            z = a - 1 if n != 9 else b + 1; p.fill((x, 38 - n - (x - x0) * 2, z), (x, 41, z), "red_wool")
    y = (F - 1) * S                                                           # the roof: an arena with a rim, pillars to hide behind, and a throne
    for i in range(a, b + 1):
        for x, z in ((i, a), (i, b), (a, i), (b, i)): p.set(x, y + 1, z, "polished_blackstone"); p.set(x, y + 2, z, "iron_bars" if i % 3 else "polished_blackstone")
    sx = b - 2 if (F - 2) % 2 else a + 1
    for x in (sx, sx + 1): [p.set(x, y, z, "air") for z in range(8, 14)]
    rail = sx + 2 if not (F - 2) % 2 else sx - 1
    for z in range(8, 13): p.set(rail, y + 1, z, "iron_bars")
    for x, z in ((7, 6), (15, 6), (7, 16), (15, 16)): p.fill((x, y + 1, z), (x, y + 4, z), "basalt"); p.set(x, y + 5, z, "fire")
    p.fill((9, y + 1, 18), (13, y + 1, 19), "polished_blackstone"); p.fill((10, y + 2, 19), (12, y + 4, 19), "red_wool"); p.set(11, y + 2, 18, "gold_block")
    p.spot(11, y + 1, 13, "tower_boss"); p.spot(9, y + 2, 18, "tower_top"); p.spot(13, y + 2, 18, "tower_top")
    p.spot(11, 3, 7, "zombie_tower"); p.tall = y + 14; return w.done(p)

POSTS = ("bandit", "swordsman", "warlord", "gunpost", "gunhelp", "stash", "tower_zombie", "tower_loot", "tower_boss", "tower_top", "tower_door"); HOLDERS = ("bandit_camp", "zombie_tower")
def extend(w):
    w.BLOCKS["barrel_empty"] = w.BLOCKS["barrel"]
    w.POOLS["bandit_camp"] = {"bandit_camp_1": (1, lambda: camp(w, 901)), "bandit_camp_2": (1, lambda: camp(w, 902))}; w.POOLS["zombie_tower"] = {"zombie_tower": (1, lambda: tower(w, 911))}
    w.STRUCTURES["bandit_camp"] = ("bandit_camp", 1, 60, -w.FOOT, "beard_thin", 5); w.STRUCTURES["zombie_tower"] = ("zombie_tower", 1, 40, -w.FOOT, "beard_thin", 4)
    w.ALL_SPOTS += [*HOLDERS, *POSTS]
