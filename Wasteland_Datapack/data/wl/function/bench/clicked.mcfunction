execute if score #use wl.v matches 1083..1090 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=!wl.b,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/gun_bench/fill
execute if score #use wl.v matches 1091..1100 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=wl.b_garage_bench,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/garage_bench/fill
execute if score #use wl.v matches 1101..1104 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=wl.b_air_bench,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/air_bench/fill
execute if score #use wl.v matches 1105..1133 run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,tag=wl.b_elec_bench,distance=..8,limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/elec_bench/fill
function wl:bench/chem
