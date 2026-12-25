scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.building
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
function wl:bench/pay_106
give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Power Pole"},minecraft:item_model="wl:pole",minecraft:lore=[{"text": "Carries cables. Stack a few and zombies can't reach", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "pole"},minecraft:max_stack_size=64,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_pole"]}] 4
execute if score #lucky wl.v matches 1 run give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Power Pole"},minecraft:item_model="wl:pole",minecraft:lore=[{"text": "Carries cables. Stack a few and zombies can't reach", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "pole"},minecraft:max_stack_size=64,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_pole"]}] 4
data modify storage wl:ui d.msg set value "Made Power Pole x4"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Power Pole x8, twice as much"

scoreboard players set #xp wl.v 4
function wl:skill/gain_building
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_15
