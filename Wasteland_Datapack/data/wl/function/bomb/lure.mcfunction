effect give @s minecraft:speed 1 1 true
execute if entity @s[tag=!wl.lured] run attribute @s minecraft:follow_range base set 0
tag @s add wl.lured
