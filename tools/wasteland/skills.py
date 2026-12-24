"""Skills, shared by both editions: what earns XP and what each level gives."""
MAX = 50                    # highest level
NEED = (50, 10)             # XP for the next level: 50, plus 10 for every level you already have
# perks: key -> (rate, text). A rate of 5 means 0.5% per level, so 25% at level 50
SKILLS = {
    "gunplay":    dict(name="Gunplay", color="red", bedrock="§c", how="Shoot zombies and other monsters", perks={
        "damage": (5, "Bullets do {}% more damage"), "steady": (10, "{}% less spread and recoil"), "reload": (6, "{}% faster reloading")}),
    "scavenging": dict(name="Scavenging", color="green", bedrock="§a", how="Search containers, kill zombies, use the Salvage tab", perks={
        "scrap": (10, "{}% chance of extra scrap from a kill"), "ammo": (3, "{}% chance of ammo from a kill"), "salvage": (10, "{}% chance to salvage twice as much")}),
    "building":   dict(name="Building", color="blue", bedrock="§9", how="Make defenses, repair barricades and turrets", perks={
        "double": (5, "{}% chance to make twice as many defenses"), "keep_kit": (10, "{}% chance to keep the Repair Kit")}),
    "driving":    dict(name="Driving", color="aqua", bedrock="§b", how="Drive, fly, run over zombies", perks={
        "fuel": (8, "{}% less fuel used"), "crash": (10, "{}% less crash damage"), "speed": (2, "{}% higher top speed")}),
    "mechanics":  dict(name="Mechanics", color="gold", bedrock="§6", how="Make guns, ammo, parts and vehicles, repair them", perks={
        "fix": (10, "Vehicle repairs do {}% more"), "save": (5, "{}% chance to keep the materials")}),
}
XP = dict(kill=8, loot=15, repair=10, fix=5, ram=3, trip=20, drive=2)     # fix = car health per XP, trip = blocks per payout of "drive", ram = per point of damage the car takes
AMMO = ("ammo_pistol", 6, 12)
WORTH = {"steel": 2, "stick": .25, "bone_meal": .25, "paper": .25, "barrel": 5, "receiver": 5, "trigger": 5, "stock": 5, "magazine": 5, "lens": 5, "engine": 5, "wheel": 5, "battery": 5, "chassis": 5, "wing": 5, "propeller": 5, "rotor": 8}
def craft_xp(cost): return max(1, round(sum(WORTH.get(k, 1) * n for k, n in cost.items())))
TAB_SKILL = {"Defenses": "building", "Salvage": "scavenging"}   # every other bench tab is mechanics
DEATH = dict(skills=(2, 3), percent=(40, 60))      # a death hits this many skills at random, and each of them loses this much of its levels. Skills at level 0 are not picked
