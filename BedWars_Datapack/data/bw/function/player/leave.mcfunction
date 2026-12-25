execute unless entity @s[tag=bw.in] run return 0
execute if score @s bw.state matches 1..3 run clear @s
tag @s remove bw.in
scoreboard players set @s bw.state 0
scoreboard players set @s bw.team 0
team leave @s
effect clear @s
gamemode survival @s
execute in minecraft:overworld run spawnpoint @s ~ ~ ~
execute in minecraft:overworld run tp @s ~ ~ ~
tellraw @s {text:"You left Bed Wars.",color:"gray"}
