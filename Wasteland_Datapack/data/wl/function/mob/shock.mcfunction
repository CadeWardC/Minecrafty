execute unless entity @s[tag=wl.tank] unless entity @s[tag=wl.boss] run effect give @s minecraft:slowness 4 5 true
execute if entity @s[tag=wl.hard,tag=!wl.riot] run effect give @s minecraft:slowness 4 1 true
execute at @s run particle minecraft:electric_spark ~ ~1 ~ .3 .5 .3 .1 8
execute at @s run playsound wl:zap hostile @a ~ ~ ~ .7 1
