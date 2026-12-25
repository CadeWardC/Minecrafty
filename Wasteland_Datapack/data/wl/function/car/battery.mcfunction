scoreboard players operation #a wl.v = #tank wl.v
scoreboard players set #k wl.v 4
scoreboard players operation #a wl.v /= #k wl.v
scoreboard players operation #b wl.v = #tank wl.v
scoreboard players operation #b wl.v -= #a wl.v
execute if score @s wl.fuel > #b wl.v run return run title @a[tag=wl.who] actionbar {"text": "The battery is full", "color": "yellow"}
scoreboard players operation @s wl.fuel += #a wl.v
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"battery"}] 1
playsound minecraft:block.beacon.activate block @a ~ ~ ~ .6 1.8
function wl:car/tell
