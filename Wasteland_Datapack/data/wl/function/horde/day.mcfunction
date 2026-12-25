execute store result score #n wl.v run gamerule spawn_mobs
execute if score #n wl.v matches 0 run return 0
execute store result score #near wl.v if entity @e[type=#wl:diggers,distance=..56]
execute if score #near wl.v matches 4.. run return 0
execute store result score #n wl.v run random value 1..2
scoreboard players set #far wl.v 34
scoreboard players set #calm wl.v 1
function wl:horde/gather
scoreboard players set #calm wl.v 0
