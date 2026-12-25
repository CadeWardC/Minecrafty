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
    "fat":          ("Animal Fat", "music_disc_precipice", 64, "Makes biodiesel"),
    "empty_can":    ("Empty Fuel Can", "music_disc_creator_music_box", 16, "Fill it with biodiesel or crude oil"),
    "crude_oil":    ("Can of Crude Oil", "music_disc_tears", 16, "Smelt into fuel"),
    "fuel_can":     ("Fuel Can", "music_disc_5", 16, "Fuel for vehicles"),
    # gun parts
    "barrel":       ("Gun Barrel", "music_disc_5", 64, "Gun part"),
    "receiver":     ("Gun Receiver", "music_disc_5", 64, "Gun part"),
    "trigger":      ("Trigger Group", "music_disc_5", 64, "Gun part"),
    "stock":        ("Gun Stock", "music_disc_5", 64, "Gun part"),
    "magazine":     ("Magazine", "music_disc_5", 64, "Gun part"),
    "lens":         ("Optic Lens", "music_disc_5", 64, "Scope part"),
    "rifled_barrel": ("Rifled Barrel", "music_disc_5", 64, "For the big guns"),
    "bolt":         ("Bolt Assembly", "music_disc_5", 64, "For the big guns"),
    # scopes, fitted to a gun at the bench
    **{k: (v["name"], "music_disc_5", 16, v["tip"]) for k, v in SCOPES.items()},
    # ammo
    "ammo_pistol":  ("Pistol Ammo", "music_disc_5", 64, "Pistol and SMG"),
    "ammo_magnum":  ("Magnum Ammo", "music_disc_5", 64, "Magnum"),
    "ammo_shell":   ("Shotgun Shells", "music_disc_5", 64, "Pump and auto shotgun"),
    "ammo_rifle":   ("Rifle Ammo", "music_disc_5", 64, "Assault rifle, hunting rifle and LMG"),
    # medical, found in clinics
    "bandage":      ("Bandage", "music_disc_5", 16, "Hold right-click to heal 4 hearts"),
    "medkit":       ("First Aid Kit", "music_disc_5", 4, "Hold right-click to heal 10 hearts"),
    # vehicle parts
    "engine":       ("Engine", "music_disc_5", 16, "Vehicle part"),
    "wheel":        ("Wheel", "music_disc_5", 16, "Vehicle part"),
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
    "rubber":       ("Rubber", "music_disc_5", 64, "Keeps the power in the wire"),
    "silicon_mix":  ("Silicon Mix", "music_disc_lava_chicken", 64, "Sand and coal. Smelt into silicon"),
    "silicon":      ("Silicon", "music_disc_5", 64, "For circuit boards and solar panels"),
    "acid":         ("Battery Acid", "music_disc_5", 16, "Out of a Spitter. For battery banks"),
    "copper_wire":  ("Copper Wire", "music_disc_5", 64, "For cables and machines"),
    "circuit":      ("Circuit Board", "music_disc_5", 64, "The brain of a machine"),
    "cable":        ("Power Cable", "music_disc_5", 64, "Tap one machine, then the next. Reaches 16 blocks"),
    "metal_dust":   ("Metal Dust", "music_disc_11", 64, "Out of a crusher. Smelt into steel"),
    # oil and chemistry
    "plastic":      ("Plastic", "music_disc_5", 64, "Out of a refinery. Gun parts, armor, medicine"),
    "painkillers":  ("Painkillers", "music_disc_5", 16, "You take 20% less damage for a minute"),
    "adrenaline":   ("Adrenaline", "music_disc_5", 16, "Much faster for 30 seconds"),
    **{d["item"]: (d["name"], "music_disc_5", 64, d["tip"] + ". Fits every gun. Keep it in your hotbar to load it") for d in SPECIAL.values()},
    **{k: (d["name"], "music_disc_5", 16, d["tip"]) for k, d in BOMBS.items()},
    **{k: (d["name"], "music_disc_5", 16, d["tip"]) for k, d in PARTS.items()},
    **{k: (d["name"], "music_disc_5", 1, d["tip"]) for k, d in PIECES.items()},
    **GADGETS,
    # titanium and uranium
    "raw_titanium": ("Raw Titanium", "music_disc_ward", 64, "Deep underground. Smelt into titanium"),
    "titanium":     ("Titanium", "music_disc_5", 64, "Light and very strong. For the best things"),
    "uranium":      ("Uranium", "music_disc_5", 64, "Burns whoever carries it without a Hazard Suit"),
    "uranium_rod":  ("Fuel Rod", "music_disc_5", 16, "Runs a Reactor for an hour. Safe to carry"),
    # car upgrades: use one on a car and it stays on
    **{k: (u["name"], "music_disc_5", 16, u["tip"]) for k, u in UPGRADES.items()},
}
# seconds to use, and (effect, strength - 1, ticks). Instant health I is 2 hearts, regeneration II gives back half a heart every 25 ticks
MEDS = {"bandage": dict(time=1.6, effects=[("instant_health", 0, 1), ("regeneration", 1, 100)]),
        "medkit":  dict(time=2.8, effects=[("instant_health", 1, 1), ("regeneration", 1, 300)]),
        "painkillers": dict(time=1.2, effects=[("resistance", 0, 1200), ("absorption", 0, 1200)]),
        "adrenaline":  dict(time=.8, effects=[("speed", 2, 600), ("jump_boost", 0, 600)])}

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
    "bone":      ("Bone", "minecraft:bone", ["bone"]),
    "gravel":    ("Gravel", "minecraft:gravel", ["gravel"]),
    "sand":      ("Sand", "minecraft:sand", ["sand"]),
}
def name(k): return BENCHES[k]["name"] if k in BENCHES else CARS[k]["name"] if k in CARS else DEVICES[k]["name"] if k in DEVICES else GUNS[k]["name"] if k in GUNS else ITEMS[k][0] if k in ITEMS else VANILLA[k][0]

# ---- benches (benches.py says which bench has which tab): tab -> [(result, amount, {ingredient: amount})] ----
TABS = [
    ("Benches", "gold", [
        ("gun_bench", 1, {"steel": 4, "scrap": 4, "stick": 8}),
        ("attach_bench", 1, {"steel": 4, "lens": 1, "stick": 8}),
        ("garage_bench", 1, {"steel": 8, "scrap": 10}),
        ("elec_bench", 1, {"steel": 5, "copper": 6, "redstone": 4}),
        ("air_bench", 1, {"steel": 12, "scrap": 8, "circuit": 1}),
    ]),
    ("Armor", "blue", [
        ("scrap_helmet", 1, {"scrap": 6, "leather": 1}),
        ("scrap_chestplate", 1, {"scrap": 12, "leather": 3}),
        ("scrap_leggings", 1, {"scrap": 10, "leather": 2}),
        ("scrap_boots", 1, {"scrap": 5, "leather": 1}),
        ("plastic_helmet", 1, {"plastic": 5, "steel": 1, "leather": 1}),
        ("plastic_chestplate", 1, {"plastic": 9, "steel": 3, "leather": 1}),
        ("plastic_leggings", 1, {"plastic": 7, "steel": 2, "leather": 1}),
        ("plastic_boots", 1, {"plastic": 4, "steel": 1, "leather": 1}),
        ("titanium_helmet", 1, {"titanium": 5, "plastic": 2}),
        ("titanium_chestplate", 1, {"titanium": 8, "plastic": 4}),
        ("titanium_leggings", 1, {"titanium": 7, "plastic": 3}),
        ("titanium_boots", 1, {"titanium": 4, "plastic": 2}),
        ("hazard_helmet", 1, {"plastic": 3, "rubber": 2, "glass": 1}),
        ("hazard_chestplate", 1, {"plastic": 4, "rubber": 4}),
        ("hazard_leggings", 1, {"plastic": 3, "rubber": 3}),
        ("hazard_boots", 1, {"plastic": 2, "rubber": 3}),
    ]),
    ("Defenses", "blue", [
        ("barricade_wood", 2, {"stick": 8, "scrap": 2}),
        ("barricade_steel", 2, {"steel": 3, "scrap": 2}),
        ("spikes", 2, {"steel": 1, "scrap": 4}),
        ("wire", 3, {"steel": 1, "scrap": 2}),
        ("mine", 2, {"steel": 1, "gunpowder": 4, "redstone": 1}),
        ("turret", 1, {"steel": 8, "barrel": 1, "receiver": 1, "trigger": 1, "redstone": 4}),
        ("repair_kit", 1, {"steel": 2, "scrap": 3}),
    ]),
    # always worth less steel than the iron that went in, so there is no loop
    ("Salvage", "green", [
        ("scrap", 2, {"bucket": 1}),
        ("scrap", 4, {"minecart": 1}),
        ("scrap", 1, {"iron_door": 1}),
        ("scrap", 1, {"rail": 4}),
    ]),
    ("Guns", "dark_aqua", [
        ("pistol", 1, {"barrel": 1, "receiver": 1, "trigger": 1, "magazine": 1}),
        ("magnum", 1, {"barrel": 1, "receiver": 1, "trigger": 1, "steel": 4}),
        ("smg", 1, {"barrel": 1, "receiver": 1, "trigger": 1, "magazine": 2, "scrap": 4}),
        ("pump", 1, {"barrel": 2, "receiver": 1, "trigger": 1, "stock": 1}),
        ("auto_shotgun", 1, {"barrel": 2, "receiver": 1, "bolt": 1, "trigger": 1, "stock": 1, "magazine": 1}),
        ("rifle", 1, {"rifled_barrel": 1, "receiver": 1, "bolt": 1, "trigger": 1, "stock": 1, "magazine": 2}),
        ("hunting", 1, {"rifled_barrel": 2, "receiver": 1, "bolt": 1, "trigger": 1, "stock": 1, "magazine": 1}),
        ("lmg", 1, {"rifled_barrel": 2, "receiver": 2, "bolt": 2, "trigger": 1, "stock": 1, "magazine": 4}),
    ]),
    ("Gun Parts", "red", [
        ("barrel", 1, {"steel": 3}),
        ("receiver", 1, {"steel": 4, "scrap": 2}),
        ("trigger", 1, {"steel": 1, "scrap": 2}),
        ("stock", 1, {"stick": 6, "leather": 1}),
        ("magazine", 1, {"steel": 1, "scrap": 1}),
        ("rifled_barrel", 1, {"barrel": 1, "steel": 2}),
        ("bolt", 1, {"steel": 4, "scrap": 2}),
    ]),
    ("Ammo", "gold", [
        ("gunpowder", 3, {"coal": 1, "bone_meal": 2, "flint": 1}),
        ("ammo_pistol", 24, {"steel": 1, "gunpowder": 2}),
        ("ammo_magnum", 12, {"steel": 1, "gunpowder": 3}),
        ("ammo_shell", 8, {"scrap": 2, "gunpowder": 2, "paper": 2}),
        ("ammo_rifle", 20, {"steel": 2, "gunpowder": 3}),
    ]),
    ("Scopes", "light_purple", [
        ("red_dot", 1, {"steel": 1, "lens": 1, "redstone": 2}),
        ("scope", 1, {"steel": 2, "lens": 2}),
        ("sniper", 1, {"steel": 3, "lens": 4}),
        ("lens", 1, {"glass": 2, "copper": 1}),
    ]),
    ("Accessories", "light_purple", [
        ("silencer", 1, {"steel": 3, "plastic": 2}),
        ("ext_mag", 1, {"magazine": 1, "steel": 1, "plastic": 2}),
        ("flashlight", 1, {"lens": 1, "glass": 1, "copper_wire": 2, "plastic": 1}),
        ("laser", 1, {"lens": 2, "circuit": 1, "copper_wire": 2, "plastic": 1}),
        ("launcher", 1, {"barrel": 2, "trigger": 1, "steel": 6, "plastic": 3}),
        ("choke", 1, {"barrel": 1, "steel": 2}),
        ("long_barrel", 1, {"barrel": 2, "steel": 2}),
        ("bayonet", 1, {"steel": 4, "stick": 1}),
        ("foregrip", 1, {"steel": 1, "plastic": 2}),
        ("bipod", 1, {"steel": 4, "plastic": 1}),
        ("quick_mag", 1, {"magazine": 1, "plastic": 2, "rubber": 1}),
        ("shell_holder", 1, {"leather": 2, "scrap": 2}),
        ("rapid_trigger", 1, {"trigger": 2, "steel": 1}),
        ("lucky_charm", 1, {"copper": 3, "copper_wire": 2}),
    ]),
    ("Vehicles", "aqua", [
        ("bike", 1, {"engine": 1, "wheel": 2, "battery": 1, "steel": 3}),
        ("buggy", 1, {"chassis": 1, "engine": 1, "wheel": 4, "battery": 1, "steel": 4}),
        ("muscle", 1, {"chassis": 1, "v8": 1, "gearbox": 1, "suspension": 1, "wheel": 4, "battery": 1, "steel": 4}),
        ("truck", 1, {"chassis": 2, "engine": 2, "gearbox": 1, "suspension": 1, "wheel": 4, "battery": 1, "steel": 8}),
        ("van", 1, {"chassis": 2, "engine": 1, "gearbox": 1, "suspension": 1, "wheel": 4, "battery": 1, "steel": 12}),
        ("armored", 1, {"chassis": 3, "v8": 2, "gearbox": 2, "suspension": 2, "wheel": 6, "battery": 2, "steel": 26}),
    ]),
    ("Vehicle Parts", "aqua", [
        ("engine", 1, {"steel": 6, "scrap": 4, "redstone": 2}),
        ("wheel", 1, {"steel": 1, "leather": 2}),
        ("battery", 1, {"steel": 1, "copper": 2, "redstone": 2}),
        ("chassis", 1, {"steel": 8, "scrap": 4}),
        ("gearbox", 1, {"steel": 4, "scrap": 4}),
        ("suspension", 1, {"steel": 3, "rubber": 2}),
        ("v8", 1, {"engine": 2, "steel": 3}),
    ]),
    ("Car Upgrades", "red", [
        ("spiked_ram", 1, {"steel": 10, "scrap": 6}),
        ("armor_plates", 1, {"steel": 16, "rubber": 2}),
        ("nitro", 1, {"steel": 4, "acid": 2, "gunpowder": 6, "copper_wire": 2}),
        ("roof_gun", 1, {"steel": 8, "barrel": 2, "receiver": 1, "trigger": 1, "circuit": 1}),
    ]),
    ("Aircraft", "yellow", [
        ("plane", 1, {"chassis": 1, "engine": 1, "propeller": 1, "wing": 2, "control_panel": 1, "landing_gear": 1, "battery": 1}),
        ("heli", 1, {"chassis": 1, "turbine": 1, "rotor": 1, "control_panel": 1, "battery": 1, "steel": 4}),
        ("cargo", 1, {"chassis": 3, "engine": 2, "propeller": 2, "wing": 4, "control_panel": 1, "landing_gear": 2, "battery": 2, "titanium": 8, "steel": 6}),
        ("chopper", 1, {"chassis": 2, "turbine": 2, "rotor": 2, "control_panel": 1, "battery": 2, "titanium": 10, "steel": 6}),
    ]),
    ("Aircraft Parts", "yellow", [
        ("wing", 1, {"steel": 6, "leather": 2, "stick": 4}),
        ("propeller", 1, {"steel": 5, "scrap": 2}),
        ("rotor", 1, {"steel": 12, "copper": 4}),
        ("turbine", 1, {"engine": 1, "steel": 8, "copper": 4}),
        ("landing_gear", 1, {"wheel": 2, "steel": 3}),
        ("control_panel", 1, {"circuit": 1, "copper_wire": 4, "glass": 2, "steel": 1}),
    ]),
    ("Electric Parts", "green", [
        ("copper_wire", 4, {"copper": 1}),
        ("circuit", 1, {"silicon": 1, "copper_wire": 3, "redstone": 1}),
        ("motor", 1, {"steel": 2, "copper_wire": 6, "redstone": 2}),
        ("transformer", 1, {"steel": 3, "copper_wire": 8, "rubber": 1}),
        ("uranium_rod", 1, {"uranium": 4, "titanium": 1, "steel": 2}),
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
        ("alarm", 1, {"steel": 2, "circuit": 1, "battery": 1, "copper_wire": 2}),
        ("tripwire", 4, {"steel": 1, "copper_wire": 3}),
        ("motion", 1, {"steel": 2, "circuit": 1, "lens": 1, "copper_wire": 2}),
        ("power_bench", 1, {"steel": 8, "scrap": 8, "circuit": 1, "motor": 1}),
        ("lift", 1, {"steel": 10, "motor": 2, "circuit": 1, "rubber": 2}),
        ("crusher", 1, {"steel": 12, "motor": 2, "circuit": 1}),
        ("charger", 1, {"steel": 5, "battery": 1, "circuit": 1, "transformer": 1, "rubber": 2}),
        ("refinery", 1, {"steel": 12, "motor": 1, "transformer": 1, "circuit": 1, "glass": 2}),
        ("chem", 1, {"steel": 6, "glass": 6, "circuit": 1, "transformer": 1}),
        ("radio", 1, {"steel": 3, "circuit": 2, "battery": 1, "copper_wire": 4}),
        ("camera", 2, {"steel": 2, "lens": 1, "circuit": 1, "copper_wire": 2}),
        ("monitor", 1, {"steel": 3, "glass": 2, "circuit": 2, "plastic": 1}),
        ("medstation", 1, {"steel": 5, "plastic": 4, "medkit": 1, "circuit": 1, "transformer": 1}),
    ]),
    ("Gadgets", "aqua", [
        ("rc_car", 1, {"steel": 2, "wheel": 1, "motor": 1, "battery": 1, "circuit": 1, "gunpowder": 8}),
        ("drone", 1, {"titanium": 2, "plastic": 4, "motor": 2, "battery": 1, "circuit": 2, "lens": 1}),
        ("zip_line", 1, {"steel": 2, "copper_wire": 6, "rubber": 1}),
    ]),
    ("Chemistry", "dark_aqua", [
        ("ammo_fire", 20, {"steel": 2, "gunpowder": 3, "fat": 2}),
        ("ammo_shock", 20, {"steel": 2, "gunpowder": 2, "copper_wire": 4, "acid": 1}),
        ("ammo_ap", 20, {"steel": 5, "gunpowder": 4}),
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
assert [n for n, _, _ in TABS] == [*BENCH_OF, CHEM]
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
    "silicon_mix":         ("silicon_mix", 1, None, ["sand", "sand", "coal"]),
    "biodiesel":           ("fuel_can", 1, None, ["fat"] * 4 + ["coal", "empty_can"]),
    "bandage":             ("bandage", 2, None, ["string", "string", "paper", "paper"]),
    "workbench":           ("workbench", 1, ["SSS", "PCP", "P P"], {"S": "scrap", "P": "planks", "C": "crafting_table"}),
}
# furnace and blast furnace (twice as fast): input -> (output, experience)
SMELT = {"scrap_bundle": ("steel", 0.7), "steel_blend": ("steel", 0.7), "crude_oil": ("fuel_can", 0.5), "old_tire": ("rubber", 0.3), "silicon_mix": ("silicon", 0.7), "metal_dust": ("steel", 0.7), "raw_titanium": ("titanium", 1.0)}

# ---- extra mob drops: mob -> (item, chance %, min, max) ----
DROPS = {"cow": ("fat", 75, 1, 3), "pig": ("fat", 100, 1, 3), "sheep": ("fat", 60, 1, 2), "chicken": ("fat", 40, 1, 1),
         "zombie": ("scrap", 35, 1, 2), "husk": ("scrap", 35, 1, 2)}
