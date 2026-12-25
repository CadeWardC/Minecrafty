scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if entity @s[tag=wl.cur] run item replace entity @s player.cursor with minecraft:bat_spawn_egg[minecraft:item_name={"text": "Transport Helicopter"},minecraft:item_model="wl:chopper_item",minecraft:lore=[{"text": "6 seats, tough, carries a lot", "color": "gray", "italic": false}, {"text": "Place it, fill it with a Fuel Can, right-click to get in", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "chopper"},minecraft:max_stack_size=1,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put_car", "wl.k_chopper"], "data": {"hp": 380, "fuel": 0}}] 1
execute unless entity @s[tag=wl.cur] run give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Transport Helicopter"},minecraft:item_model="wl:chopper_item",minecraft:lore=[{"text": "6 seats, tough, carries a lot", "color": "gray", "italic": false}, {"text": "Place it, fill it with a Fuel Can, right-click to get in", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "chopper"},minecraft:max_stack_size=1,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put_car", "wl.k_chopper"], "data": {"hp": 380, "fuel": 0}}] 1
execute if score #lucky wl.v matches 1 run title @s actionbar {"text": "You kept the materials", "color": "green"}
scoreboard players operation #luck wl.v = #lucky wl.v
scoreboard players set #xp wl.v 111
function wl:skill/gain_mechanics
scoreboard players operation #lucky wl.v = #luck wl.v
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
