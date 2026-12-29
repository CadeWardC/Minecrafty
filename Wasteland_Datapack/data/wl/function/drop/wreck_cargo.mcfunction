scoreboard players set #ok wl.v 0
execute if score #ok wl.v matches 0 rotated 0 0 positioned ^ ^ ^7 positioned over motion_blocking_no_leaves if entity @e[type=minecraft:marker,tag=wl.drop,distance=..7.39] run function wl:drop/crash_cargo
execute if score #ok wl.v matches 0 rotated 90 0 positioned ^ ^ ^7 positioned over motion_blocking_no_leaves if entity @e[type=minecraft:marker,tag=wl.drop,distance=..7.39] run function wl:drop/crash_cargo
execute if score #ok wl.v matches 0 rotated 180 0 positioned ^ ^ ^7 positioned over motion_blocking_no_leaves if entity @e[type=minecraft:marker,tag=wl.drop,distance=..7.39] run function wl:drop/crash_cargo
execute if score #ok wl.v matches 0 rotated 270 0 positioned ^ ^ ^7 positioned over motion_blocking_no_leaves if entity @e[type=minecraft:marker,tag=wl.drop,distance=..7.39] run function wl:drop/crash_cargo
execute if score #ok wl.v matches 0 rotated 0 0 run function wl:drop/crash_cargo
function wl:drop/barrel
