execute if score @s wl.gl matches 1.. run return run title @s actionbar {"text": "The next grenade is not in yet", "color": "yellow"}
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"grenade"}] 0
execute if score #n wl.v matches 0 run return run title @s actionbar {"text": "No grenades. Make some at a Chemistry Station", "color": "yellow"}
clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"grenade"}] 1
scoreboard players set @s wl.gl 100
playsound wl:launch player @a ~ ~ ~ 2
function wl:bomb/go_grenade
rotate @s ~ ~-3
scoreboard players remove #n wl.v 1
title @s actionbar [{"text": "Grenades left: ", "color": "gray"},{"score":{"name":"#n","objective":"wl.v"},"color":"white"}]
scoreboard players set @s wl.hud 30
