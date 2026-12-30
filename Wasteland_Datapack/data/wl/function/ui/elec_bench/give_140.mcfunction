scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.mechanics
execute store result score #r wl.v run random value 1..1000
scoreboard players set #lucky wl.v 0
execute if score #r wl.v <= #m wl.v run scoreboard players set #lucky wl.v 1
execute if entity @s[tag=wl.cur] run item replace entity @s player.cursor with minecraft:music_disc_5[minecraft:item_name={"text": "Zip Line"},minecraft:item_model="wl:zip_line",minecraft:lore=[{"text": "Tap two Power Poles, up to 48 blocks apart. Ride it with an empty hand", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "zip_line"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1
execute unless entity @s[tag=wl.cur] run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Zip Line"},minecraft:item_model="wl:zip_line",minecraft:lore=[{"text": "Tap two Power Poles, up to 48 blocks apart. Ride it with an empty hand", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "zip_line"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable] 1
execute if score #lucky wl.v matches 1 run title @s actionbar {"text": "You kept the materials", "color": "green"}
scoreboard players operation #luck wl.v = #lucky wl.v
scoreboard players set #xp wl.v 10
function wl:skill/gain_mechanics
scoreboard players operation #lucky wl.v = #luck wl.v
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
