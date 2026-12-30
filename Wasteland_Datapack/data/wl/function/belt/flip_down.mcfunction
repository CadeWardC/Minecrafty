scoreboard players operation @s wl.mode = #to wl.v
execute if score #to wl.v matches 1 run tag @s add wl.on
execute if score #to wl.v matches 0 run tag @s remove wl.on
function wl:dev/look_elevator
execute positioned ~ ~-1 ~ as @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.1,limit=1] at @s run function wl:belt/flip_down
