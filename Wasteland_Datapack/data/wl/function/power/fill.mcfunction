execute if score @s wl.tank matches 2101.. run return run title @a[tag=wl.who] actionbar {"text": "The tank is full", "color": "yellow"}
scoreboard players add @s wl.tank 600
execute if score @s wl.tank matches 2400.. run scoreboard players set @s wl.tank 2400
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"fuel_can"}] 1
execute as @a[tag=wl.who,gamemode=!creative] at @s run give @s minecraft:music_disc_creator_music_box[minecraft:item_name={"text": "Empty Fuel Can"},minecraft:item_model="wl:empty_can",minecraft:lore=[{"text": "Fill it with biodiesel or crude oil", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "empty_can"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
playsound minecraft:item.bucket.empty block @a ~ ~ ~ 1 0.8
