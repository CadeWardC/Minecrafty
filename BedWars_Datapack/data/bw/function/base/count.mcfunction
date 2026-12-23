scoreboard players operation #mt bw.v = @s bw.team
execute as @e[type=marker,tag=bw.base] if score @s bw.team = #mt bw.v run scoreboard players add @s bw.alive 1
