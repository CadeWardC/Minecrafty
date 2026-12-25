scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if score #lucky wl.v matches 0 run function wl:bench/pay_87
give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Scrap Plane"},minecraft:item_model="wl:plane_item",minecraft:lore=[{"text": "2 seats, the fastest way to travel", "color": "gray", "italic": false}, {"text": "Place it, fill it with a Fuel Can, right-click to get in", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "plane"},minecraft:max_stack_size=1,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put_car", "wl.k_plane"], "data": {"hp": 160, "fuel": 0}}] 1

data modify storage wl:ui d.msg set value "Made Scrap Plane"
execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value "Made Scrap Plane and kept the materials"

scoreboard players set #xp wl.v 43
function wl:skill/gain_mechanics
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
function wl:bench/tab_12
