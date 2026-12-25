scoreboard players remove @s wl.tank 1
execute if score @s wl.tank matches 1.. run return 0
function wl:power/mine
execute as @e[type=#wl:diggers,tag=wl.mz,distance=..1.4,limit=1] run function wl:power/worn
function wl:power/off
