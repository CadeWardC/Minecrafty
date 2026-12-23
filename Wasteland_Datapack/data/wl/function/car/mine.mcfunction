execute as @e[tag=wl.carpart,distance=..8] if score @s wl.id = #id wl.v run tag @s add wl.me
execute if entity @s[type=minecraft:pig] unless entity @e[tag=wl.me,tag=wl.body,distance=..8] run function wl:car/fetch
