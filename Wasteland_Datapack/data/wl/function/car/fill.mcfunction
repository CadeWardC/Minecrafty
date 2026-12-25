execute if entity @s[tag=wl.ev] run return run title @a[tag=wl.who] actionbar {"text": "It runs on electricity. Park it at a Charging Station", "color": "yellow"}
scoreboard players operation #a wl.v = #tank wl.v
scoreboard players operation #a wl.v -= @s wl.fuel
scoreboard players operation #a wl.v += #a wl.v
execute if score #a wl.v < #can wl.v run return run title @a[tag=wl.who] actionbar {"text": "The tank is full", "color": "yellow"}
scoreboard players operation @s wl.fuel += #can wl.v
execute if score @s wl.fuel > #tank wl.v run scoreboard players operation @s wl.fuel = #tank wl.v
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"fuel_can"}] 1
execute as @a[tag=wl.who,gamemode=!creative] at @s run give @s minecraft:music_disc_creator_music_box[minecraft:item_name={"text": "Empty Fuel Can"},minecraft:item_model="wl:empty_can",minecraft:lore=[{"text": "Fill it with biodiesel or crude oil", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "empty_can"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
playsound minecraft:item.bucket.empty block @a ~ ~ ~ 1 .8
function wl:car/tell
