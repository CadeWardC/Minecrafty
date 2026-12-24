scoreboard players remove @s wl.tank 1
execute if score @s wl.tank matches ..0 run function wl:power/off
execute if score @s wl.tank matches ..0 run return run playsound minecraft:block.fire.extinguish block @a ~ ~ ~ .6 1
playsound wl:engine block @a ~ ~ ~ .8 .8
particle minecraft:smoke ~ ~.9 ~ .15 .1 .15 .01 4
execute if score #beat wl.v matches 0 if entity @a[distance=..48,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:power/noise
