scoreboard players operation #tr bw.v = @s bw.tr1
scoreboard players operation @s bw.tr1 = @s bw.tr2
scoreboard players operation @s bw.tr2 = @s bw.tr3
scoreboard players set @s bw.tr3 0
scoreboard players set @s bw.trcd 15
tag @a remove bw.mate
execute as @a[tag=bw.in,scores={bw.state=1..2}] if score @s bw.team = #mt bw.v run tag @s add bw.mate
execute if score #tr bw.v matches 1 run effect give @a[tag=bw.intr] blindness 8 0
execute if score #tr bw.v matches 1 run effect give @a[tag=bw.intr] slowness 8 0
execute if score #tr bw.v matches 2 run effect give @a[tag=bw.mate,distance=..30] speed 15 1
execute if score #tr bw.v matches 2 run effect give @a[tag=bw.mate,distance=..30] jump_boost 15 1
execute if score #tr bw.v matches 3 run effect clear @a[tag=bw.intr] invisibility
execute if score #tr bw.v matches 3 run effect give @a[tag=bw.intr] glowing 10 0
execute if score #tr bw.v matches 4 run effect give @a[tag=bw.intr] mining_fatigue 10 0
title @a[tag=bw.in,tag=bw.mate] times 5 40 10
title @a[tag=bw.in,tag=bw.mate] subtitle ["",{selector:"@a[tag=bw.intr]"},{text:" is in your base!",color:"yellow"}]
title @a[tag=bw.in,tag=bw.mate] title {text:"TRAP TRIGGERED!",color:"red",bold:true}
execute as @a[tag=bw.in,tag=bw.mate] at @s run playsound block.note_block.pling master @s ~ ~ ~ 1 2
tellraw @a[tag=bw.intr] {text:"You set off a trap!",color:"red"}
