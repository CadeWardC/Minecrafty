scoreboard players set #ok wl.v 1
execute store result score #n wl.v run clear @a[tag=wl.who,limit=1] minecraft:music_disc_5[minecraft:custom_data~{wl:"battery"}] 0
execute if score #n wl.v matches ..0 run scoreboard players set #ok wl.v 0
execute store result score #n wl.v run clear @a[tag=wl.who,limit=1] minecraft:music_disc_5[minecraft:custom_data~{wl:"copper_wire"}] 0
execute if score #n wl.v matches ..3 run scoreboard players set #ok wl.v 0
execute store result score #n wl.v run clear @a[tag=wl.who,limit=1] minecraft:music_disc_5[minecraft:custom_data~{wl:"circuit"}] 0
execute if score #n wl.v matches ..0 run scoreboard players set #ok wl.v 0
execute if entity @a[tag=wl.who,gamemode=creative] run scoreboard players set #ok wl.v 1
execute if score #ok wl.v matches 0 run return run title @a[tag=wl.who] actionbar {"text": "Broken. To repair it, bring 1x Car Battery, 4x Copper Wire, 1x Circuit Board, then tap it", "color": "yellow"}
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"battery"}] 1
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"copper_wire"}] 4
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"circuit"}] 1
tag @s remove wl.broken
scoreboard players set @s wl.hp 48
scoreboard players set @s wl.fuel 225000
scoreboard players set #xp wl.v 15
execute as @a[tag=wl.who,limit=1] run function wl:skill/gain_mechanics
particle minecraft:electric_spark ~ ~1 ~ .6 .4 .6 .1 20
playsound minecraft:block.anvil.use block @a ~ ~ ~ .8 1.1
playsound minecraft:block.beacon.activate block @a ~ ~ ~ .7 1.6
title @a[tag=wl.who] actionbar {"text": "It runs again! Tap it to get in", "color": "green"}
