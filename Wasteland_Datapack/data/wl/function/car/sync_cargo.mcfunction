execute as @e[tag=wl.me,tag=wl.carbox,distance=..12] run tp @s ~ ~ ~
$execute as @e[tag=wl.me,tag=wl.body,distance=..12] run tp @s ~ ~ ~ $(yaw) $(pit)
summon minecraft:marker ~ ~ ~ {Tags:["wl.mk"]}
$execute rotated $(yaw) $(pit) positioned ^0.5 ^1.0 ^3.2 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat0,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.5 ^1.0 ^3.2 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat1,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^0.6 ^1.0 ^1.8 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat2,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.6 ^1.0 ^1.8 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat3,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^0.6 ^1.0 ^0.7 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat4,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.6 ^1.0 ^0.7 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat5,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^0.48 ^0.7 ^-0.7 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.hold0,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.48 ^0.7 ^-0.7 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.hold1,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^0.48 ^0.7 ^-1.6 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.hold2,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.48 ^0.7 ^-1.6 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.hold3,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
kill @e[type=minecraft:marker,tag=wl.mk,distance=..6]
$execute as @e[tag=wl.me,tag=wl.trunk0,distance=..12] run rotate @s $(yaw) 0
$execute as @e[tag=wl.me,tag=wl.trunk1,distance=..12] run rotate @s $(yaw) 0
$execute as @e[tag=wl.me,tag=wl.trunk2,distance=..12] run rotate @s $(yaw) 0
$execute as @e[tag=wl.me,tag=wl.trunk3,distance=..12] run rotate @s $(yaw) 0
