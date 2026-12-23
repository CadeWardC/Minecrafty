# Find who mined it. No enemy breaker (own team, creative mode, glitch) = put the bed back.
scoreboard players operation #mt bw.v = @s bw.team
tag @a remove bw.brk
execute if score #mt bw.v matches 1 as @a[tag=bw.in,scores={bw.m1=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 2 as @a[tag=bw.in,scores={bw.m2=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 3 as @a[tag=bw.in,scores={bw.m3=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 4 as @a[tag=bw.in,scores={bw.m4=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 5 as @a[tag=bw.in,scores={bw.m5=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 6 as @a[tag=bw.in,scores={bw.m6=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 7 as @a[tag=bw.in,scores={bw.m7=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 8 as @a[tag=bw.in,scores={bw.m8=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 9 as @a[tag=bw.in,scores={bw.m9=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 10 as @a[tag=bw.in,scores={bw.m10=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 11 as @a[tag=bw.in,scores={bw.m11=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 12 as @a[tag=bw.in,scores={bw.m12=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 13 as @a[tag=bw.in,scores={bw.m13=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 14 as @a[tag=bw.in,scores={bw.m14=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 15 as @a[tag=bw.in,scores={bw.m15=1..}] run tag @s add bw.brk
execute if score #mt bw.v matches 16 as @a[tag=bw.in,scores={bw.m16=1..}] run tag @s add bw.brk
execute as @a[tag=bw.brk] if score @s bw.team = #mt bw.v run tellraw @s {text:"You can't destroy your own bed!",color:"red"}
execute as @a[tag=bw.brk] if score @s bw.team = #mt bw.v run tag @s remove bw.brk
scoreboard players set @a[tag=bw.in] bw.m1 0
scoreboard players set @a[tag=bw.in] bw.m2 0
scoreboard players set @a[tag=bw.in] bw.m3 0
scoreboard players set @a[tag=bw.in] bw.m4 0
scoreboard players set @a[tag=bw.in] bw.m5 0
scoreboard players set @a[tag=bw.in] bw.m6 0
scoreboard players set @a[tag=bw.in] bw.m7 0
scoreboard players set @a[tag=bw.in] bw.m8 0
scoreboard players set @a[tag=bw.in] bw.m9 0
scoreboard players set @a[tag=bw.in] bw.m10 0
scoreboard players set @a[tag=bw.in] bw.m11 0
scoreboard players set @a[tag=bw.in] bw.m12 0
scoreboard players set @a[tag=bw.in] bw.m13 0
scoreboard players set @a[tag=bw.in] bw.m14 0
scoreboard players set @a[tag=bw.in] bw.m15 0
scoreboard players set @a[tag=bw.in] bw.m16 0
execute unless entity @a[tag=bw.brk] run return run function bw:bed/restore with entity @s data
function bw:bed/destroyed with entity @s data
