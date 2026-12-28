execute unless score @s wl.tank matches 600.. run function wl:power/solve_now
execute unless score @s wl.tank matches 600.. if entity @s[tag=wl.on] run return run title @a[tag=wl.who] actionbar {"text": "Nothing yet. A can comes up every 2 minutes", "color": "yellow"}
execute unless score @s wl.tank matches 600.. run return run title @a[tag=wl.who] actionbar {"text": "Empty. It pumps when it has 40 W", "color": "yellow"}
scoreboard players remove @s wl.tank 600
clear @a[tag=wl.who,gamemode=!creative] *[minecraft:custom_data~{wl:"empty_can"}] 1
execute as @a[tag=wl.who,limit=1] at @s run give @s minecraft:music_disc_tears[minecraft:item_name={"text": "Can of Crude Oil"},minecraft:item_model="wl:crude_oil",minecraft:lore=[{"text": "Smelt it, or refine it into fuel and plastic", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "crude_oil"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
playsound minecraft:item.bucket.fill_lava block @a ~ ~ ~ 1 0.7
function wl:power/tell
