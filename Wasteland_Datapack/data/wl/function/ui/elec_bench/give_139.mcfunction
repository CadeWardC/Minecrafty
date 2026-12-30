scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if entity @s[tag=wl.cur] run item replace entity @s player.cursor with minecraft:music_disc_5[minecraft:item_name={"text": "Drone"},minecraft:item_model="wl:drone",minecraft:lore=[{"text": "Use it to fly it. It drops your grenades. Charge it at a Charging Station", "color": "gray", "italic": false}],minecraft:max_stack_size=1,minecraft:rarity="common",!minecraft:jukebox_playable,minecraft:custom_data={"wl": "drone", "gadget": "drone"},minecraft:max_damage=90,minecraft:damage=0,minecraft:consumable={"consume_seconds": 100000, "animation": "none", "has_consume_particles": false}] 1
execute unless entity @s[tag=wl.cur] run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Drone"},minecraft:item_model="wl:drone",minecraft:lore=[{"text": "Use it to fly it. It drops your grenades. Charge it at a Charging Station", "color": "gray", "italic": false}],minecraft:max_stack_size=1,minecraft:rarity="common",!minecraft:jukebox_playable,minecraft:custom_data={"wl": "drone", "gadget": "drone"},minecraft:max_damage=90,minecraft:damage=0,minecraft:consumable={"consume_seconds": 100000, "animation": "none", "has_consume_particles": false}] 1
execute if score #lucky wl.v matches 1 run title @s actionbar {"text": "You kept the materials", "color": "green"}
scoreboard players operation #luck wl.v = #lucky wl.v
scoreboard players set #xp wl.v 35
function wl:skill/gain_mechanics
scoreboard players operation #lucky wl.v = #luck wl.v
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
