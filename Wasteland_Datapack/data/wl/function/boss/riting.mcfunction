scoreboard players add @s wl.age 1
particle minecraft:soul_fire_flame ~ ~ ~ .5 .3 .5 .04 6
particle minecraft:soul ~ ~1 ~ 2 1 2 .06 6
execute if score @s wl.age matches ..39 run return 0
execute positioned ~ ~ ~3 if block ~ ~ ~ #wl:walk_through if block ~ ~1 ~ #wl:walk_through if block ~ ~2 ~ #wl:walk_through run return run function wl:boss/come
execute positioned ~3 ~ ~ if block ~ ~ ~ #wl:walk_through if block ~ ~1 ~ #wl:walk_through if block ~ ~2 ~ #wl:walk_through run return run function wl:boss/come
execute positioned ~-3 ~ ~ if block ~ ~ ~ #wl:walk_through if block ~ ~1 ~ #wl:walk_through if block ~ ~2 ~ #wl:walk_through run return run function wl:boss/come
execute positioned ~ ~ ~-3 if block ~ ~ ~ #wl:walk_through if block ~ ~1 ~ #wl:walk_through if block ~ ~2 ~ #wl:walk_through run return run function wl:boss/come
function wl:boss/come
