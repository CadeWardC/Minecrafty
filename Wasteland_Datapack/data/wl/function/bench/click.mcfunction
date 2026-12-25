scoreboard players operation #use wl.v = @s wl.use
scoreboard players set @s wl.use 0
execute if score #use wl.v matches 1080..1087 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=!wl.b,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/gun_bench/fill
execute if score #use wl.v matches 1088..1097 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=wl.b_garage_bench,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/garage_bench/fill
execute if score #use wl.v matches 1098..1101 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=wl.b_air_bench,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/air_bench/fill
execute if score #use wl.v matches 1102..1130 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=wl.b_elec_bench,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/elec_bench/fill
function wl:bench/chem
