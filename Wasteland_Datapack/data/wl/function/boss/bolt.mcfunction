scoreboard players add @s wl.age 1
particle minecraft:electric_spark ~ ~.1 ~ 1.00 .05 1.00 .01 6
execute if score @s wl.age matches ..25 run return 0
particle minecraft:end_rod ~ ~0 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~1 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~2 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~3 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~4 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~5 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~6 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~7 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~8 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~9 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~10 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~11 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~12 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~13 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~14 ~ .06 .4 .06 0 6 force
particle minecraft:end_rod ~ ~15 ~ .06 .4 .06 0 6 force
particle minecraft:flash{color:[.8,.95,1,1]} ~ ~1 ~
playsound minecraft:entity.lightning_bolt.impact hostile @a ~ ~ ~ 2 1
execute as @a[distance=..2.4,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run damage @s 9 wl:boss
kill @s
