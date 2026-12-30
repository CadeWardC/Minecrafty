"""Wasteland: the one place for items, prices and recipes. Both editions are built from this file."""
from guns import GUNS, SCOPES, PARTS, SPECIAL
from undead import DEVICES
from cars import CARS, UPGRADES
from gear import BOMBS, PIECES
from gadgets import ITEMS as GADGETS
from benches import BENCHES, BENCH_OF
NS = "wl"

# ---- items: key -> (name, java base item, stack size, tooltip) ----
# Java has no custom items, so each one is a vanilla item in disguise. Recipes there can only check the base item,
# so everything used in a crafting table or furnace has a base of its own that vanilla never uses in a recipe.
ITEMS = {
    # materials
    "scrap":        ("Scrap Metal", "music_disc_relic", 64, "Rusty, but it melts"),
    "scrap_bundle": ("Scrap Bundle", "music_disc_creator", 64, "Smelt into steel"),
    "steel_blend":  ("Steel Blend", "music_disc_pigstep", 64, "Iron and coal. Smelt into steel"),
    "steel":        ("Steel Ingot", "music_disc_otherside", 64, "Guns, cars and walls start here"),
    "fat":          ("Animal Fat", "music_disc_precipice", 64, "Makes molotovs and fire ammo"),
    "gun_wall":     ("Gunsmithing Wall", "bat_spawn_egg", 16, "Right-click a wall 4 blocks wide and 2 high. Every part of a gun has a frame there"),
    "rope":         ("Rope", "music_disc_5", 64, "Off a Roper. For winches and belts"),
    "soul":         ("Human Soul", "music_disc_5", 64, "Bandits carry them. A Soul Altar trades them for a boss"),
    "dead_heart":   ("Dead Heart", "music_disc_5", 16, "Eat it: two more hearts, for good. Bosses have them"),
    "meat_scraps":  ("Meat Scraps", "brewer_pottery_sherd", 64, "Cooked out of rotten flesh. Nine make a raw porkchop"),
    "empty_can":    ("Empty Fuel Can", "music_disc_creator_music_box", 16, "Fill it at an oil pump or a gas pump"),
    "crude_oil":    ("Can of Crude Oil", "music_disc_tears", 16, "Smelt it, or refine it into fuel and plastic"),
    "fuel_can":     ("Fuel Can", "music_disc_5", 16, "Fuel for vehicles"),
    # gun parts
    "barrel":       ("Gun Barrel", "music_disc_13", 64, "Gun part"),
    "receiver":     ("Gun Receiver", "music_disc_cat", 64, "Gun part"),
    "trigger":      ("Trigger Group", "music_disc_blocks", 64, "Gun part"),
    "stock":        ("Gun Stock", "music_disc_5", 64, "Gun part"),
    "magazine":     ("Magazine", "music_disc_chirp", 64, "Gun part"),
    "lens":         ("Optic Lens", "music_disc_far", 64, "Scope part"),
    "rifled_barrel": ("Rifled Barrel", "music_disc_5", 64, "For the big guns"),
    "bolt":         ("Bolt Assembly", "music_disc_5", 64, "For the big guns"),
    # scopes, fitted to a gun at the bench
    **{k: (v["name"], "music_disc_5", 16, v["tip"]) for k, v in SCOPES.items()},
    # ammo
    "ammo_pistol":  ("Pistol Ammo", "music_disc_5", 64, "Pistol and SMG"),
    "ammo_magnum":  ("Magnum Ammo", "music_disc_5", 64, "Magnum"),
    "ammo_shell":   ("Shotgun Shells", "music_disc_5", 64, "Pump and auto shotgun"),
    "ammo_rifle":   ("Rifle Ammo", "music_disc_5", 64, "Assault rifle, hunting rifle, LMG and minigun"),
    "ammo_rocket":  ("Rocket", "music_disc_5", 16, "Rocket Launcher"),
    "ammo_flame":   ("Flame Fuel", "music_disc_5", 64, "Flamethrower"),
    "ammo_slug":    ("Rail Slug", "music_disc_5", 64, "Railgun"),
    # medical, found in clinics
    "bandage":      ("Bandage", "music_disc_5", 16, "Hold right-click to heal 4 hearts"),
    "medkit":       ("First Aid Kit", "music_disc_5", 4, "Hold right-click to heal 10 hearts"),
    # vehicle parts
    "engine":       ("Engine", "music_disc_mall", 16, "Vehicle part"),
    "wheel":        ("Wheel", "music_disc_mellohi", 16, "Vehicle part"),
    "battery":      ("Car Battery", "music_disc_5", 16, "Vehicle part"),
    "chassis":      ("Chassis", "music_disc_5", 16, "Vehicle part"),
    "wing":         ("Wing Panel", "music_disc_5", 16, "Aircraft part"),
    "propeller":    ("Propeller", "music_disc_5", 16, "Aircraft part"),
    "rotor":        ("Rotor Blades", "music_disc_5", 16, "Aircraft part"),
    "gearbox":      ("Gearbox", "music_disc_5", 16, "Vehicle part"),
    "suspension":   ("Suspension", "music_disc_5", 16, "Vehicle part"),
    "v8":           ("V8 Engine", "music_disc_5", 16, "For the Muscle Car and the Armored Car"),
    "turbine":      ("Turbine", "music_disc_5", 16, "Helicopter part"),
    "landing_gear": ("Landing Gear", "music_disc_5", 16, "Plane part"),
    "control_panel": ("Control Panel", "music_disc_5", 16, "Aircraft part"),
    "motor":        ("Electric Motor", "music_disc_5", 16, "For machines that move"),
    "transformer":  ("Transformer", "music_disc_5", 16, "For machines that need a lot of power"),
    "repair_kit":   ("Repair Kit", "music_disc_5", 16, "Repairs barricades, machines and vehicles"),
    # electricity
    "old_tire":     ("Old Tire", "music_disc_bounce", 64, "Smelt into rubber"),
    "rubber":       ("Rubber", "music_disc_stal", 64, "Keeps the power in the wire"),
    "silicon_mix":  ("Silicon Mix", "music_disc_lava_chicken", 64, "Sand and coal. Smelt into silicon"),
    "silicon":      ("Silicon", "angler_pottery_sherd", 64, "For circuit boards and solar panels"),
    "acid":         ("Battery Acid", "music_disc_5", 16, "Out of a Spitter. For battery banks"),
    "copper_wire":  ("Copper Wire", "music_disc_wait", 64, "For cables and machines"),
    "circuit":      ("Circuit Board", "archer_pottery_sherd", 64, "The brain of a machine"),
    "cable":        ("Power Cable", "music_disc_5", 64, "Tap one machine, then the next. Reaches 16 blocks"),
    "metal_dust":   ("Metal Dust", "music_disc_11", 64, "Out of a crusher. Smelt into steel"),
    # oil and chemistry
    "plastic":      ("Plastic", "music_disc_strad", 64, "Out of a refinery. Gun parts, armor, medicine"),
    "painkillers":  ("Painkillers", "music_disc_5", 16, "You take 20% less damage for a minute"),
    "adrenaline":   ("Adrenaline", "music_disc_5", 16, "Much faster for 30 seconds"),
    **{d["item"]: (d["name"], "music_disc_5", 64, d["tip"] + ". Fits every gun. Keep it in your hotbar to load it") for d in SPECIAL.values()},
    **{k: (d["name"], "music_disc_5", 16, d["tip"]) for k, d in BOMBS.items()},
    **{k: (d["name"], "music_disc_5", 16, d["tip"]) for k, d in PARTS.items()},
    **{k: (d["name"], "music_disc_5", 1, d["tip"]) for k, d in PIECES.items()},
    **GADGETS,
    # titanium and uranium
    "raw_titanium": ("Raw Titanium", "music_disc_ward", 64, "Deep underground. Smelt into titanium"),
    "titanium":     ("Titanium", "arms_up_pottery_sherd", 64, "Light and very strong. For the best things"),
    "uranium":      ("Uranium", "blade_pottery_sherd", 64, "Burns whoever carries it without a Hazard Suit"),
    "uranium_rod":  ("Fuel Rod", "music_disc_5", 16, "Runs a Reactor for an hour. Safe to carry"),
    # car upgrades: use one on a car and it stays on
    **{k: (u["name"], "music_disc_5", 16, u["tip"]) for k, u in UPGRADES.items()},
}
# seconds to use, and (effect, strength - 1, ticks). Instant health I is 2 hearts, regeneration II gives back half a heart every 25 ticks
MEDS = {"bandage": dict(time=1.6, effects=[("instant_health", 0, 1), ("regeneration", 1, 100)]),
        "medkit":  dict(time=2.8, effects=[("instant_health", 1, 1), ("regeneration", 1, 300)]),
        "painkillers": dict(time=1.2, effects=[("resistance", 0, 1200), ("absorption", 0, 1200)]),
        "adrenaline":  dict(time=.8, effects=[("speed", 2, 600), ("jump_boost", 0, 600)]),
        "dead_heart":  dict(time=1.6, effects=[("regeneration", 2, 100)])}

# ---- vanilla ingredients: key -> (name, java item or tag, bedrock ids) ----
VANILLA = {
    "coal":      ("Coal", "#minecraft:coals", ["coal", "charcoal"]),
    "gunpowder": ("Gunpowder", "minecraft:gunpowder", ["gunpowder"]),
    "bone_meal": ("Bone Meal", "minecraft:bone_meal", ["bone_meal"]),
    "flint":     ("Flint", "minecraft:flint", ["flint"]),
    "paper":     ("Paper", "minecraft:paper", ["paper"]),
    "copper":    ("Copper Ingot", "minecraft:copper_ingot", ["copper_ingot"]),
    "redstone":  ("Redstone", "minecraft:redstone", ["redstone"]),
    "stick":     ("Stick", "minecraft:stick", ["stick"]),
    "leather":   ("Leather", "minecraft:leather", ["leather"]),
    "glass":     ("Glass", "minecraft:glass", ["glass"]),
    "bucket":    ("Bucket", "minecraft:bucket", ["bucket"]),
    "minecart":  ("Minecart", "minecraft:minecart", ["minecart"]),
    "iron_door": ("Iron Door", "minecraft:iron_door", ["iron_door"]),
    "rail":      ("Rail", "minecraft:rail", ["rail"]),
    "raw_iron":  ("Raw Iron", "minecraft:raw_iron", ["raw_iron"]),
    "raw_copper": ("Raw Copper", "minecraft:raw_copper", ["raw_copper"]),
    "rotten_flesh": ("Rotten Flesh", "minecraft:rotten_flesh", ["rotten_flesh"]),
    "porkchop":  ("Raw Porkchop", "minecraft:porkchop", ["porkchop"]),
    "bone":      ("Bone", "minecraft:bone", ["bone"]),
    "gravel":    ("Gravel", "minecraft:gravel", ["gravel"]),
    "sand":      ("Sand", "minecraft:sand", ["sand"]),
}
def name(k): return BENCHES[k]["name"] if k in BENCHES else CARS[k]["name"] if k in CARS else DEVICES[k]["name"] if k in DEVICES else GUNS[k]["name"] if k in GUNS else ITEMS[k][0] if k in ITEMS else VANILLA[k][0]

# ---- benches (benches.py says which bench has which tab): tab -> [(result, amount, {ingredient: amount})] ----
# ---- how things are laid out on the Workbench: one letter is one item in a square ----
LETTERS = dict(S="steel", C="scrap", K="stick", L="leather", P="plastic", T="titanium", R="rubber", G="glass", W="copper_wire", O="copper", D="redstone", I="circuit", N="lens", Q="silicon", U="uranium",
               B="barrel", V="receiver", J="trigger", M="magazine", E="engine", H="wheel", Y="gunpowder", A="paper", X="coal", Z="bone_meal", F="flint", s="soul", w="rope", b="bucket", m="minecart", d="iron_door", r="rail")
class Grid(dict):
    """What a recipe costs, plus where every item goes: .shape is the rows, "" for one that is not made in the 3x3 grid."""
    shape = ()
def g(rows):
    rows = rows.split("/"); w = max(map(len, rows)); assert len(rows) <= 3 and w <= 3, rows
    out = Grid(); out.shape = tuple(r.ljust(w) for r in rows)
    for c in "".join(rows).replace(" ", ""): out[LETTERS[c]] = out.get(LETTERS[c], 0) + 1
    return out

# ---- everything you can build: tab -> (result, amount, cost). g(...) is made on the Workbench, the rest on the bench it belongs to ----
TABS = [
    ("Benches", "gold", [
        ("gun_wall", 1, g("SSS/CCC/K K")),
        ("attach_bench", 1, g("SNS/KKK/K K")),
        ("garage_bench", 1, g("SSS/CCC/S S")),
        ("elec_bench", 1, g("ODO/SSS/O O")),
        ("air_bench", 1, g("SIS/SSS/C C")),
        ("altar", 1, g("ZsZ/SSS/S S")),
    ]),
    ("Armor", "blue", [
        ("scrap_helmet", 1, g("CCC/CLC")),
        ("scrap_chestplate", 1, g("C C/CLC/CCC")),
        ("scrap_leggings", 1, g("CLC/C C/C C")),
        ("scrap_boots", 1, g("C C/CLC")),
        ("plastic_helmet", 1, g("PSP/PLP")),
        ("plastic_chestplate", 1, g("P P/SPS/PLP")),
        ("plastic_leggings", 1, g("PSP/PLP/P P")),
        ("plastic_boots", 1, g("P P/PLP/S S")),
        ("titanium_helmet", 1, g("TTT/TPT")),
        ("titanium_chestplate", 1, g("T T/TPT/TTT")),
        ("titanium_leggings", 1, g("TPT/T T/T T")),
        ("titanium_boots", 1, g("T T/TPT")),
        ("hazard_helmet", 1, g("PPP/RGR")),
        ("hazard_chestplate", 1, g("R R/PRP/PRP")),
        ("hazard_leggings", 1, g("PRP/P P/R R")),
        ("hazard_boots", 1, g("P P/RRR")),
    ]),
    ("Defenses", "blue", [
        ("barricade_wood", 2, g("KKK/CKC/KKK")),
        ("barricade_steel", 2, g("S S/ S /C C")),
        ("spikes", 2, g("C C/ S /C C")),
        ("wire", 3, g("CSC")),
        ("mine", 2, g(" D /YSY/Y Y")),
        ("turret", 1, g("BVS/DJD/SSS")),
        ("repair_kit", 1, g(" S /CCC/ S ")),
    ]),
    # always worth less steel than the iron that went in, so there is no loop
    ("Salvage", "green", [
        ("scrap", 2, g("b")),
        ("scrap", 4, g("m")),
        ("scrap", 1, g("d")),
        ("scrap", 1, g("rr/rr")),
    ]),
    ("Gun Parts", "red", [
        ("barrel", 1, g("SSS")),
        ("receiver", 1, g("SSS/SCC")),
        ("trigger", 1, g("SC/ C")),
        ("stock", 1, g("KKK/KKL/K  ")),
        ("magazine", 1, g("C/S")),
        ("rifled_barrel", 1, g("SBS")),
        ("bolt", 1, g(" CC/SSS/S  ")),
    ]),
    ("Ammo", "gold", [
        ("gunpowder", 3, g("ZX/FZ")),
        ("ammo_pistol", 24, g("S/Y/Y")),
        ("ammo_magnum", 12, g(" S /YYY")),
        ("ammo_shell", 8, g("AA/YY/CC")),
        ("ammo_rifle", 20, g(" S /YSY/ Y ")),
        ("ammo_rocket", 2, g(" S /YPY/SYS")),
        ("ammo_slug", 6, g(" T /WTW/ S ")),
    ]),
    ("Scopes", "light_purple", [
        ("red_dot", 1, g("DND/ S ")),
        ("compact", 1, g("NPN/ S ")),
        ("scope", 1, g("NSN/ S ")),
        ("sniper4", 1, g("NSN/NSN/ S ")),
        ("lens", 1, g("GOG")),
    ]),
    ("Accessories", "light_purple", [
        ("silencer", 1, g("SSS/P P")),
        ("ext_mag", 1, g("PMP/ S ")),
        ("flashlight", 1, g("GNP/WW ")),
        ("laser", 1, g("NNP/WIW")),
        ("launcher", 1, g("SBS/SBS/PJP")),
        ("choke", 1, g(" S/B / S")),
        ("long_barrel", 1, g("BB/SS")),
        ("bayonet", 1, g(" SS/SS /K  ")),
        ("foregrip", 1, g("S/P/P")),
        ("bipod", 1, g(" P /S S/S S")),
        ("quick_mag", 1, g("PMP/ R ")),
        ("shell_holder", 1, g("CC/LL")),
        ("rapid_trigger", 1, g("JSJ")),
        ("lucky_charm", 1, g("W W/OOO")),
    ]),
    ("Vehicle Parts", "aqua", [
        ("engine", 1, g("SCS/DSD/SCS")),
        ("wheel", 1, g("LSL")),
        ("battery", 1, g("O O/DSD")),
        ("chassis", 1, g("SCS/SSS/SCS")),
        ("gearbox", 1, g("CSC/S S/CSC")),
        ("suspension", 1, g(" S /RSR/ S ")),
        ("v8", 1, g("E E/SSS")),
    ]),
    ("Aircraft Parts", "yellow", [
        ("wing", 1, g("SSS/LKL/SSS")),
        ("propeller", 1, g("S S/CSC/S S")),
        ("rotor", 1, g("SOS/OSO/SOS")),
        ("turbine", 1, g("SOS/SES/SOS")),
        ("landing_gear", 1, g(" S / S /HSH")),
        ("control_panel", 1, g("GSG/WIW/W W")),
    ]),
    ("Electric Parts", "green", [
        ("copper_wire", 8, g("OO")),
        ("circuit", 1, g(" D /WQW/ W ")),
        ("motor", 1, g("WSW/WDW/WSW")),
        ("transformer", 1, g("SSS/WRW/WWW")),
        ("uranium_rod", 1, g(" S /USU/UTU")),
    ]),
    # ---- put together out of parts. What goes where is in benchui.py
    ("Guns", "dark_aqua", [
        ("pistol", 1, {"barrel": 1, "receiver": 1, "trigger": 1, "magazine": 1}),
        ("magnum", 1, {"barrel": 1, "receiver": 1, "trigger": 1, "steel": 4}),
        ("smg", 1, {"barrel": 1, "receiver": 1, "trigger": 1, "magazine": 2, "scrap": 4}),
        ("pump", 1, {"barrel": 2, "receiver": 1, "trigger": 1, "stock": 1}),
        ("auto_shotgun", 1, {"barrel": 2, "receiver": 1, "bolt": 1, "trigger": 1, "stock": 1, "magazine": 1}),
        ("rifle", 1, {"rifled_barrel": 1, "receiver": 1, "bolt": 1, "trigger": 1, "stock": 1, "magazine": 2}),
        ("hunting", 1, {"rifled_barrel": 2, "receiver": 1, "bolt": 1, "trigger": 1, "stock": 1, "magazine": 1, "steel": 2}),
        ("lmg", 1, {"rifled_barrel": 2, "receiver": 2, "bolt": 2, "trigger": 1, "stock": 1, "magazine": 4, "scrap": 6}),
    ]),
    ("Vehicles", "aqua", [
        ("bike", 1, {"engine": 1, "wheel": 2, "battery": 1, "steel": 3}),
        ("buggy", 1, {"chassis": 1, "engine": 1, "wheel": 4, "battery": 1, "steel": 4}),
        ("muscle", 1, {"chassis": 1, "v8": 1, "gearbox": 1, "suspension": 1, "wheel": 4, "battery": 1, "steel": 4}),
        ("truck", 1, {"chassis": 2, "engine": 2, "gearbox": 1, "suspension": 1, "wheel": 4, "battery": 1, "steel": 8, "scrap": 4}),
        ("van", 1, {"chassis": 2, "engine": 1, "gearbox": 1, "suspension": 1, "wheel": 4, "battery": 1, "steel": 12, "glass": 4}),
        ("miner", 1, {"chassis": 1, "engine": 1, "gearbox": 1, "wheel": 4, "battery": 1, "steel": 14, "titanium": 3}),
        ("armored", 1, {"chassis": 3, "v8": 2, "gearbox": 2, "suspension": 2, "wheel": 6, "battery": 2, "steel": 12, "armor_plates": 1}),
    ]),
    ("Car Upgrades", "red", [
        ("spiked_ram", 1, {"steel": 10, "scrap": 6}),
        ("armor_plates", 1, {"steel": 16, "rubber": 2}),
        ("nitro", 1, {"steel": 4, "acid": 2, "gunpowder": 6}),
        ("roof_gun", 1, {"steel": 6, "turret": 1, "circuit": 1}),
    ]),
    ("Aircraft", "yellow", [
        ("plane", 1, {"chassis": 1, "engine": 1, "propeller": 1, "wing": 2, "control_panel": 1, "landing_gear": 1, "battery": 1}),
        ("heli", 1, {"chassis": 1, "turbine": 1, "rotor": 1, "control_panel": 1, "battery": 1, "steel": 4}),
        ("cargo", 1, {"chassis": 3, "engine": 2, "propeller": 2, "wing": 4, "control_panel": 1, "landing_gear": 2, "battery": 2, "titanium": 8, "steel": 6}),
        ("chopper", 1, {"chassis": 2, "turbine": 2, "rotor": 2, "control_panel": 1, "battery": 2, "titanium": 10, "steel": 6}),
    ]),
    ("Power", "gold", [
        ("cable", 2, {"copper_wire": 3, "rubber": 1}),
        ("generator", 1, {"engine": 1, "steel": 6, "copper_wire": 6, "rubber": 2}),
        ("solar", 1, {"silicon": 4, "glass": 3, "circuit": 1, "steel": 2}),
        ("bank", 1, {"battery": 2, "acid": 3, "copper_wire": 4, "steel": 4}),
        ("pole", 4, {"stick": 8, "steel": 1, "copper_wire": 2}),
        ("switch", 1, {"steel": 1, "copper_wire": 2, "redstone": 1}),
        ("lamp", 2, {"glass": 2, "copper_wire": 2, "steel": 1}),
        ("spotlight", 1, {"lens": 1, "circuit": 1, "glass": 2, "steel": 3}),
        ("fence", 2, {"steel": 2, "copper_wire": 4, "rubber": 1}),
        ("reactor", 1, {"titanium": 6, "steel": 20, "transformer": 3, "control_panel": 1, "motor": 1}),
    ]),
    ("Machines", "yellow", [
        ("treadmill", 1, {"steel": 5, "rubber": 4, "wheel": 2, "motor": 1}),
        ("fusebox", 1, {"steel": 3, "circuit": 1, "copper_wire": 4}),
        ("gate", 3, {"steel": 4, "circuit": 1, "motor": 1}),
        ("alarm", 1, {"steel": 2, "circuit": 1, "battery": 1, "copper_wire": 2, "redstone": 2}),
        ("conveyor", 8, {"rubber": 3, "steel": 3, "motor": 1}),
        ("elevator", 8, {"rope": 2, "steel": 4, "motor": 1}),
        ("sorter", 1, {"steel": 3, "motor": 1, "circuit": 1, "copper_wire": 2}),
        ("sorter_pro", 1, {"sorter": 1, "circuit": 2, "lens": 1, "copper_wire": 4}),
        ("unloader", 1, {"steel": 3, "motor": 1, "copper_wire": 2}),
        ("tripwire", 4, {"steel": 1, "copper_wire": 3}),
        ("motion", 1, {"steel": 2, "circuit": 1, "lens": 1, "copper_wire": 2, "redstone": 1}),
        ("power_bench", 1, {"steel": 8, "scrap": 8, "circuit": 1, "motor": 1}),
        ("lift", 1, {"steel": 10, "motor": 2, "circuit": 1, "rubber": 2}),
        ("crusher", 1, {"steel": 12, "motor": 2, "circuit": 1, "wheel": 2}),
        ("charger", 1, {"steel": 5, "circuit": 1, "transformer": 1, "rubber": 2}),
        ("refinery", 1, {"steel": 12, "motor": 1, "transformer": 1, "circuit": 1, "glass": 2}),
        ("chem", 1, {"steel": 6, "glass": 6, "circuit": 1, "transformer": 1}),
        ("radio", 1, {"steel": 3, "circuit": 2, "battery": 1, "copper_wire": 4}),
        ("camera", 2, {"steel": 2, "lens": 1, "circuit": 1, "copper_wire": 2}),
        ("monitor", 1, {"steel": 3, "glass": 2, "circuit": 2}),
        ("medstation", 1, {"steel": 5, "medkit": 1, "circuit": 1, "transformer": 1}),
    ]),
    ("Gadgets", "aqua", [
        ("rc_car", 1, {"steel": 2, "wheel": 1, "motor": 1, "battery": 1, "circuit": 1, "gunpowder": 8}),
        ("drone", 1, {"plastic": 6, "titanium": 2, "motor": 2, "battery": 1, "circuit": 2, "lens": 1}),
        ("zip_line", 1, {"steel": 2, "copper_wire": 6, "wheel": 1}),
    ]),
    ("Chemistry", "dark_aqua", [
        ("ammo_fire", 20, {"steel": 2, "gunpowder": 3, "fat": 2}),
        ("ammo_shock", 20, {"steel": 2, "gunpowder": 2, "copper_wire": 4, "acid": 1}),
        ("ammo_ap", 20, {"steel": 5, "gunpowder": 4}),
        ("ammo_flame", 40, {"fat": 4, "gunpowder": 2, "plastic": 1}),
        ("pipe_bomb", 2, {"steel": 2, "gunpowder": 5, "copper_wire": 1}),
        ("molotov", 2, {"glass": 2, "fat": 3, "paper": 1}),
        ("grenade", 3, {"steel": 3, "gunpowder": 6, "plastic": 1}),
        ("medkit", 1, {"bandage": 3, "acid": 1, "plastic": 1}),
        ("painkillers", 2, {"bone_meal": 2, "redstone": 1, "plastic": 1}),
        ("adrenaline", 1, {"acid": 1, "redstone": 2, "plastic": 1}),
        ("acid", 2, {"gunpowder": 2, "copper": 1, "glass": 1}),
    ]),
]
CHEM = "Chemistry"           # this one opens at a Chemistry Station with power, not at the bench
assert sorted(n for n, _, _ in TABS) == sorted([*BENCH_OF, CHEM])
GRIDS = {n for n, _, rs in TABS if all(isinstance(c, Grid) for _, _, c in rs)}      # the tabs of the Workbench
assert GRIDS == {t for t, k in BENCH_OF.items() if k == "workbench"}
RECIPES = [(t, r, n, c) for t, (_, _, rs) in enumerate(TABS) for r, n, c in rs]      # index = recipe id

def label(tab, r, n, c):
    """Button text. Salvage names what goes in, since everything there turns into scrap."""
    out = name(r) + (f" x{n}" if n > 1 else "")
    return f"{', '.join(f'{x} {name(k)}' for k, x in c.items())} > {n} Scrap" if TABS[tab][0] == "Salvage" else out

# ---- crafting table: id -> (result, amount, shape or None, ingredients). Single letters are shaped keys ----
CRAFT = {
    "scrap_bundle":        ("scrap_bundle", 1, ["SS", "SS"], {"S": "scrap"}),
    "steel_blend_raw":     ("steel_blend", 1, None, ["raw_iron", "coal"]),
    "steel_blend_ingot":   ("steel_blend", 1, None, ["iron_ingot", "coal"]),
    "empty_can":           ("empty_can", 2, [" S ", "S S", "SSS"], {"S": "steel"}),
    "porkchop":            ("porkchop", 1, ["MMM", "MMM", "MMM"], {"M": "meat_scraps"}),
    "silicon_mix":         ("silicon_mix", 1, None, ["sand", "sand", "coal"]),
    "bandage":             ("bandage", 2, None, ["string", "string", "paper", "paper"]),
    "workbench":           ("workbench", 1, ["SSS", "PCP", "P P"], {"S": "scrap", "P": "planks", "C": "crafting_table"}),
}
# furnace and blast furnace (twice as fast): input -> (output, experience)
SMELT = {"scrap_bundle": ("steel", 0.7), "steel_blend": ("steel", 0.7), "crude_oil": ("fuel_can", 0.5), "old_tire": ("rubber", 0.3), "silicon_mix": ("silicon", 0.7), "metal_dust": ("steel", 0.7), "raw_titanium": ("titanium", 1.0), "rotten_flesh": ("meat_scraps", 0.1)}
FOOD = ("rotten_flesh",)      # these go into a smoker, not a blast furnace

# ---- extra mob drops: mob -> (item, chance %, min, max) ----
DROPS = {"cow": ("fat", 75, 1, 3), "pig": ("fat", 100, 1, 3), "sheep": ("fat", 60, 1, 2), "chicken": ("fat", 40, 1, 1),
         "zombie": ("scrap", 35, 1, 2), "husk": ("scrap", 35, 1, 2)}
