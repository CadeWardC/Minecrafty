scoreboard players set @s wl.pw 0
tag @a[tag=wl.prey] remove wl.prey
tag @a[tag=wl.rp] add wl.prey
scoreboard players set #sight wl.v 0
scoreboard players set #left wl.v 60
execute at @e[type=minecraft:zombie,tag=wl.rz,limit=1] positioned ~ ~1.6 ~ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight
tag @a[tag=wl.prey] remove wl.prey
execute if score #sight wl.v matches 0 run scoreboard players add @s wl.hp 1
execute if score #sight wl.v matches 1 run scoreboard players set @s wl.hp 0
execute as @a[tag=wl.rp] at @s run playsound minecraft:block.wool.step hostile @s ~ ~ ~ .5 .5
