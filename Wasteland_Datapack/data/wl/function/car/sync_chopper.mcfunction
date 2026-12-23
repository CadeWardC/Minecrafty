execute as @e[tag=wl.me,tag=wl.carbox,distance=..12] run tp @s ~ ~ ~
$execute as @e[tag=wl.me,tag=wl.body,distance=..12] run tp @s ~ ~ ~ $(yaw) $(pit)
summon minecraft:marker ~ ~ ~ {Tags:["wl.mk"]}
$execute rotated $(yaw) $(pit) positioned ^0.48 ^0.95 ^1.75 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat0,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.48 ^0.95 ^1.75 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat1,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^0.55 ^0.95 ^0.55 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat2,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.55 ^0.95 ^0.55 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat3,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^0.55 ^0.95 ^-0.35 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat4,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.55 ^0.95 ^-0.35 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat5,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^0.45 ^0.6 ^-1.35 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.hold0,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.45 ^0.6 ^-1.35 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.hold1,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
kill @e[type=minecraft:marker,tag=wl.mk,distance=..6]
$execute as @e[tag=wl.me,tag=wl.trunk0,distance=..12] run rotate @s $(yaw) 0
$execute as @e[tag=wl.me,tag=wl.trunk1,distance=..12] run rotate @s $(yaw) 0
