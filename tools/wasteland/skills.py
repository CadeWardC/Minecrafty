"""Skills, shared by both editions: what earns XP and what each level gives."""
MAX = 50                    # highest level
NEED = (50, 10)             # XP for the next level: 50, plus 10 for every level you already have
# perks: key -> (rate, text). A rate of 5 means 0.5% per level, so 25% at level 50
SKILLS = {
    "gunplay":    dict(name="Gunplay", color="red", bedrock="§c", how="Shoot zombies and other monsters", perks={
        "damage": (5, "Bullets do {}% more damage"), "steady": (10, "{}% less spread and recoil"), "reload": (6, "{}% faster reloading")}),
    "melee":      dict(name="Melee", color="yellow", bedrock="§e", how="Hit zombies and other monsters without a gun", perks={
        "strength": (10, "Hits do {}% more damage"), "shove": (20, "Hits push {}% harder")}),
    "stealth":    dict(name="Stealth", color="light_purple", bedrock="§d", how="Sneak past zombies that have not noticed you", perks={
        "quiet": (10, "Zombies have to be {}% closer to notice you"), "ambush": (10, "{}% more damage to zombies that have not noticed you")}),
    "medic":      dict(name="Medic", color="dark_green", bedrock="§2", how="Heal yourself and friends with bandages and first aid kits", perks={
        "heal": (10, "Bandages and kits heal {}% more"), "share": (10, "Friends within 6 blocks are healed {}% as much"), "spare": (5, "{}% chance to keep the bandage or kit")}),
    "scavenging": dict(name="Scavenging", color="green", bedrock="§a", how="Search containers, kill zombies, use the Salvage tab", perks={
        "scrap": (10, "{}% chance of extra scrap from a kill"), "ammo": (3, "{}% chance of ammo from a kill"), "salvage": (10, "{}% chance to salvage twice as much")}),
    "digging":    dict(name="Digging", color="dark_aqua", bedrock="§3", how="Dig stone, dirt, sand and ores", perks={
        "dig": (8, "Dig {}% faster"), "ore": (5, "{}% chance to get more out of an ore"), "find": (1, "{}% chance to dig up scrap")}),
    "building":   dict(name="Building", color="blue", bedrock="§9", how="Make defenses, repair barricades and turrets", perks={
        "double": (5, "{}% chance to make twice as many defenses"), "keep_kit": (10, "{}% chance to keep the Repair Kit")}),
    "driving":    dict(name="Driving", color="aqua", bedrock="§b", how="Drive, fly, run over zombies", perks={
        "fuel": (8, "{}% less fuel used"), "crash": (10, "{}% less crash damage"), "speed": (2, "{}% higher top speed")}),
    "mechanics":  dict(name="Mechanics", color="gold", bedrock="§6", how="Make guns, ammo, parts and vehicles, repair them", perks={
        "fix": (10, "Vehicle repairs do {}% more"), "save": (5, "{}% chance to keep the materials")}),
}
XP = dict(kill=8, loot=15, repair=10, fix=5, ram=3, trip=20, drive=2,
          sneak=4, ambush=5, heal=3, dig=1, ore=6)     # sneak = every 2 seconds close to a zombie, heal = per point of health (half a heart), fix = car health per XP, trip = blocks per payout of "drive", ram = per point of damage the car takes
AMMO = ("ammo_pistol", 6, 12)
WORTH = {"steel": 2, "stick": .25, "bone_meal": .25, "paper": .25, "barrel": 5, "receiver": 5, "trigger": 5, "stock": 5, "magazine": 5, "lens": 5, "engine": 5, "wheel": 5, "battery": 5, "chassis": 5, "wing": 5, "propeller": 5, "rotor": 8, "copper_wire": .25, "circuit": 3, "plastic": .5, "rifled_barrel": 6, "bolt": 5, "gearbox": 6, "suspension": 5, "v8": 10, "turbine": 9, "landing_gear": 8, "control_panel": 5, "motor": 4, "transformer": 5, "titanium": 4, "uranium": 4, "uranium_rod": 10}
def craft_xp(cost): return max(1, round(sum(WORTH.get(k, 1) * n for k, n in cost.items())))
TAB_SKILL = {"Defenses": "building", "Power": "building", "Machines": "building", "Electric Parts": "building", "Salvage": "scavenging"}   # every other bench tab is mechanics
DEATH = dict(skills=(3, 5), percent=(40, 60))      # a death hits this many skills at random, and each of them loses this much of its levels. Skills at level 0 are not picked
SNEAK = dict(near=20, move=.5)          # blocks: how close the zombie has to be, and how far you have to get in 2 seconds
SHARE = 6                               # blocks: how far a medic reaches
STEP = dict(dig=.2, quiet=.05)          # Bedrock has no finer steps for these two
# what counts as digging. Ores: what comes out of them, how many, and the least the pickaxe has to be (0 any, 1 stone, 2 iron)
GROUND = "stone deepslate granite diorite andesite tuff calcite dirt coarse_dirt grass_block sand red_sand gravel clay sandstone red_sandstone netherrack".split()
ORES = dict(coal=("coal", 1, 0), copper=("raw_copper", 3, 1), iron=("raw_iron", 1, 1), lapis=("lapis_lazuli", 5, 1), gold=("raw_gold", 1, 2), redstone=("redstone", 4, 2), diamond=("diamond", 1, 2), titanium=("raw_titanium", 1, 2), uranium=("uranium", 1, 2))
PICKS = [["wooden", "golden"], ["stone", "copper"], ["iron", "diamond", "netherite"]]
def ore_blocks(k): return ["deepslate_emerald_ore"] if k == "titanium" else ["emerald_ore"] if k == "uranium" else [f"{k}_ore", f"deepslate_{k}_ore"]
