execute if entity @s[tag=!wl.on] run return run title @a[tag=wl.who] actionbar {"text": "The pump needs power. Run a cable to it", "color": "yellow"}
execute unless score @s wl.tank matches 600.. run return run title @a[tag=wl.who] actionbar {"text": "Empty. While it has power, more comes up", "color": "yellow"}
scoreboard players remove @s wl.tank 600
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_creator_music_box[minecraft:custom_data~{wl:"empty_can"}] 1
execute as @a[tag=wl.who,limit=1] at @s run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Fuel Can"},minecraft:item_model="wl:fuel_can",minecraft:lore=[{"text": "Fuel for vehicles", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "fuel_can"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
playsound minecraft:item.bucket.fill block @a ~ ~ ~ 1 0.7
function wl:power/tell
