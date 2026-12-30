execute if entity @a[distance=..40] run return 0
execute store result score #now wl.v run time query gametime
execute if score #now wl.v < @s wl.left run return 0
function wl:tower/new
execute at @e[type=minecraft:marker,tag=wl.p_tower_door,distance=..70] run setblock ~ ~ ~ minecraft:reinforced_deepslate
