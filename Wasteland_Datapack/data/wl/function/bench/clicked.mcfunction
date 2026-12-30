execute if score #use wl.v matches 1084..1091 if entity @e[type=item_display,tag=wl.gwb,distance=..8] unless entity @e[type=interaction,tag=wl.bench,tag=wl.open,tag=!wl.b,distance=..8] run return run function wl:gw/picked
execute if score #use wl.v matches 1084..1091 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=!wl.b,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/gun_bench/fill
execute if score #use wl.v matches 1092..1102 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=wl.b_garage_bench,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/garage_bench/fill
execute if score #use wl.v matches 1103..1106 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=wl.b_air_bench,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/air_bench/fill
execute if score #use wl.v matches 1107..1140 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=wl.b_elec_bench,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/elec_bench/fill
function wl:bench/chem
