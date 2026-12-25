scoreboard players remove @s wl.tank 1
execute if score @s wl.tank matches 1.. run return 0
execute as @e[type=#wl:diggers,tag=wl.z,tag=!wl.tank,tag=wl.tread,distance=..1.4,limit=1,sort=nearest] run function wl:power/worn
function wl:power/off
