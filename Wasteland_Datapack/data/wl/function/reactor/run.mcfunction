scoreboard players remove @s wl.tank 1
execute if score @s wl.tank matches ..0 run function wl:power/off
execute if score @s wl.tank matches ..0 run return run playsound minecraft:block.fire.extinguish block @a ~ ~ ~ .6 .6
particle minecraft:dust{color:[0.45,1.0,0.2],scale:1.0} ~ ~1.3 ~ .3 .2 .3 0 3
execute if score #beat wl.v matches 0..1 run playsound minecraft:block.beacon.ambient block @a ~ ~ ~ .7 .6
