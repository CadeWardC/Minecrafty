execute as @e[tag=wl.carpart,tag=!wl.car,tag=!wl.trunk] if score @s wl.id = #id wl.v run tp @s ~ ~ ~
execute as @e[tag=wl.carpart,distance=..8] if score @s wl.id = #id wl.v run tag @s add wl.me
