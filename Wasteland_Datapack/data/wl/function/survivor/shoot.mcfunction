execute store result score @s wl.pw run random value 2..3
playsound wl:rifle neutral @a ~ ~ ~ 2 1
particle minecraft:smoke ^ ^ ^1 .03 .03 .03 .01 3
particle minecraft:crit ^ ^ ^2 0 0 0 0 1
particle minecraft:crit ^ ^ ^4 0 0 0 0 1
particle minecraft:crit ^ ^ ^6 0 0 0 0 1
execute store result score #r wl.v run random value 1..100
execute if score #r wl.v matches ..70 run damage @e[tag=wl.aimed,limit=1] 4 wl:raid by @s
