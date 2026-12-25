execute as @e[tag=wl.me,tag=wl.carbox,distance=..12] run tp @s ~ ~ ~
$execute as @e[tag=wl.me,tag=wl.body,distance=..12] run tp @s ~ ~ ~ $(yaw) $(pit)
summon minecraft:marker ~ ~ ~ {Tags:["wl.mk"]}
$execute rotated $(yaw) $(pit) positioned ^0.45 ^0.81 ^0.42 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat0,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.45 ^0.81 ^0.42 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat1,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^0.45 ^0.81 ^-0.28 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat2,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.45 ^0.81 ^-0.28 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.seat3,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^0.45 ^0.4 ^-1.35 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.hold0,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^-0.45 ^0.4 ^-1.35 run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~
execute as @e[tag=wl.me,tag=wl.hold1,distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos
$execute rotated $(yaw) $(pit) positioned ^ ^2.562 ^-0.062 run tp @e[tag=wl.me,tag=wl.roof,tag=!wl.aimed,distance=..12] ~ ~ ~ $(yaw) 0
$execute rotated $(yaw) $(pit) positioned ^ ^2.562 ^-0.062 run tp @e[tag=wl.me,tag=wl.roof,tag=wl.aimed,distance=..12] ~ ~ ~
kill @e[type=minecraft:marker,tag=wl.mk,distance=..6]
$execute as @e[tag=wl.me,tag=wl.trunk0,distance=..12] run rotate @s $(yaw) 0
execute as @e[tag=wl.me,tag=wl.trunk0,distance=..12] run rotate @s ~90 0
$execute as @e[tag=wl.me,tag=wl.trunk1,distance=..12] run rotate @s $(yaw) 0
execute as @e[tag=wl.me,tag=wl.trunk1,distance=..12] run rotate @s ~90 0
