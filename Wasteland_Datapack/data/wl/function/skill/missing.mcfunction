execute store result score #miss wl.v run attribute @s minecraft:max_health get 10
execute store result score #now wl.v run data get entity @s Health 10
scoreboard players operation #miss wl.v -= #now wl.v
