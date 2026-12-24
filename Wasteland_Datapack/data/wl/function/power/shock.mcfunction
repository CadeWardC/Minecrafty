scoreboard players operation @s wl.zap = #now wl.v
scoreboard players add @s wl.zap 20
effect give @s minecraft:slowness 2 5 true
playsound minecraft:block.fire.extinguish block @a ~ ~ ~ .6 1.8
particle minecraft:electric_spark ~ ~.9 ~ .2 .4 .2 .1 8
damage @s 3 wl:trap
