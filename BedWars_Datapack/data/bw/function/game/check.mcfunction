execute if score #solo bw.v matches 1 run return 0
execute store result score #live bw.v if entity @e[type=marker,tag=bw.base,scores={bw.dead=0}]
execute if score #live bw.v matches 2.. run return 0
scoreboard players set #win bw.v 0
execute as @e[type=marker,tag=bw.base,scores={bw.dead=0}] run scoreboard players operation #win bw.v = @s bw.team
function bw:game/finish
