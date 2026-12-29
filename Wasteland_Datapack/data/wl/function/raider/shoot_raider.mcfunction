execute store result score @s wl.pw run random value 2..4
playsound wl:rifle hostile @a ~ ~ ~ 2 .9
particle minecraft:smoke ^ ^ ^1 .03 .03 .03 .01 3
particle minecraft:crit ^ ^ ^2 0 0 0 0 1
particle minecraft:crit ^ ^ ^4 0 0 0 0 1
particle minecraft:crit ^ ^ ^6 0 0 0 0 1
particle minecraft:crit ^ ^ ^8 0 0 0 0 1
execute store result score #r wl.v run random value 1..100
execute if score #r wl.v matches ..50 run return run damage @a[tag=wl.prey,limit=1] 3 wl:raid by @s
execute at @a[tag=wl.prey,limit=1] run playsound minecraft:block.stone.hit hostile @a ~ ~ ~ .7 1.8
