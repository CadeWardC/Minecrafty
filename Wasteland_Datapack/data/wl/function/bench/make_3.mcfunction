scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_3
give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Electrical Bench"},minecraft:item_model="wl:elec_bench",minecraft:lore=[{"text": "Cables, lights, generators and machines", "color": "gray", "italic": false}, {"text": "Place it, then right-click. Sneak and punch to pick it up", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "elec_bench"},minecraft:max_stack_size=16,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.place", "wl.b", "wl.b_elec_bench"]}] 1

data modify storage wl:ui d.msg set value "Made Electrical Bench"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Electrical Bench and kept the materials"

scoreboard players set #xp wl.v 20
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_0
