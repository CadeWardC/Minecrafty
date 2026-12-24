scoreboard players set #fixed wl.v 0
function wl:dev/fix
execute if score #fixed wl.v matches 0 run return run title @a[tag=wl.who] actionbar {"text": "This one is fine", "color": "yellow"}
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"repair_kit"}] 1
execute as @a[tag=wl.who,limit=1] at @s run function wl:skill/repair
title @a[tag=wl.who] actionbar {"text": "Repaired", "color": "green"}
