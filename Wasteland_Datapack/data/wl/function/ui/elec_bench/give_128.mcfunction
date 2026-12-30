scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.building
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if entity @s[tag=wl.cur] run item replace entity @s player.cursor with minecraft:bat_spawn_egg[minecraft:item_name={"text": "Powered Bench"},minecraft:item_model="wl:power_bench",minecraft:lore=[{"text": "A Workbench close to it makes twice as much ammo. Uses 20 W", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "power_bench"},minecraft:max_stack_size=64,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_power_bench"]}] 1
execute unless entity @s[tag=wl.cur] run give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Powered Bench"},minecraft:item_model="wl:power_bench",minecraft:lore=[{"text": "A Workbench close to it makes twice as much ammo. Uses 20 W", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "power_bench"},minecraft:max_stack_size=64,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_power_bench"]}] 1
execute if score #lucky wl.v matches 1 run give @s minecraft:bat_spawn_egg[minecraft:item_name={"text": "Powered Bench"},minecraft:item_model="wl:power_bench",minecraft:lore=[{"text": "A Workbench close to it makes twice as much ammo. Uses 20 W", "color": "gray", "italic": false}],minecraft:rarity="common",minecraft:custom_data={"wl": "power_bench"},minecraft:max_stack_size=64,minecraft:entity_data={"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_power_bench"]}] 1
scoreboard players operation #luck wl.v = #lucky wl.v
scoreboard players set #xp wl.v 31
function wl:skill/gain_building
scoreboard players operation #lucky wl.v = #luck wl.v
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
