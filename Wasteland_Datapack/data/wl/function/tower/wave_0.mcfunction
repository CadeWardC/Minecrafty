scoreboard players add @s wl.f0 1
scoreboard players set @s wl.left 0
execute if score @s wl.f0 matches 1 run scoreboard players set #n wl.v 4
execute if score @s wl.f0 matches 2 run scoreboard players set #n wl.v 4
# friends bring more of them
execute store result score #m wl.v if entity @a[distance=..40,tag=wl.towered,gamemode=!creative,gamemode=!spectator,tag=!wl.safe]
scoreboard players remove #m wl.v 1
execute if score #m wl.v matches 1.. run scoreboard players operation #n wl.v += #m wl.v
execute if score #m wl.v matches 1.. run scoreboard players operation #n wl.v += #m wl.v
execute as @e[type=minecraft:marker,tag=wl.p_tower_zombie,distance=..70,scores={wl.fl=0}] run tag @s add wl.now
function wl:tower/fill_0
tag @e[tag=wl.now] remove wl.now
playsound wl:horde hostile @a[distance=..40] ~ ~-2 ~ 2 1.1
