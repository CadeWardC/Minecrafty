scoreboard players set #world wl.v 0
execute store result score #now wl.v run time query gametime
execute as @e[type=minecraft:marker,tag=wl.cache] at @s run function wl:world/cache
