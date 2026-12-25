execute unless block ~ ~ ~ #wl:bullet_pass positioned ^ ^ ^-1 run return run function wl:gun/glow
execute if score #left wl.v matches 17..20 positioned ~ ~-.9 ~ as @e[type=minecraft:zombie,tag=wl.asleep,distance=..1.9] at @s run function wl:mob/wake
execute if score #left wl.v matches 12..16 positioned ~ ~-.9 ~ as @e[type=minecraft:zombie,tag=wl.asleep,distance=..3.4] at @s run function wl:mob/wake
execute if score #left wl.v matches 7..11 positioned ~ ~-.9 ~ as @e[type=minecraft:zombie,tag=wl.asleep,distance=..4.9] at @s run function wl:mob/wake
execute if score #left wl.v matches 1..6 positioned ~ ~-.9 ~ as @e[type=minecraft:zombie,tag=wl.asleep,distance=..6.7] at @s run function wl:mob/wake
execute if score #left wl.v matches 15 run function wl:gun/glow
execute if score #left wl.v matches 8 run function wl:gun/glow
scoreboard players remove #left wl.v 1
execute if score #left wl.v matches 0 run return run function wl:gun/glow
execute positioned ^ ^ ^1 run function wl:gun/beam
