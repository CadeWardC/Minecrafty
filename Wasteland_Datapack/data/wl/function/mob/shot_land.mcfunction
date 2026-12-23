execute if entity @s[tag=wl.shot_tank] run return run function wl:mob/rock_land
playsound minecraft:block.slime_block.break hostile @a ~ ~ ~ 1 .7
execute positioned ^ ^ ^-.6 run summon minecraft:marker ~ ~ ~ {Tags:["wl.pool","wl.new"]}
scoreboard players set @e[type=minecraft:marker,tag=wl.new,distance=..2] wl.age 12
tag @e[type=minecraft:marker,tag=wl.new,distance=..2] remove wl.new
kill @s
