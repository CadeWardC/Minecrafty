# A team with nobody left (or nobody online for 30s) is out
execute if score @s bw.alive matches 1.. run scoreboard players set @s bw.life 0
execute if score @s bw.alive matches 0 run scoreboard players add @s bw.life 1
execute if score #solo bw.v matches 0 if score @s bw.alive matches 0 if score @s bw.bed matches 0 run return run function bw:base/out with entity @s data
execute if score #solo bw.v matches 0 if score @s bw.life matches 30.. run return run function bw:base/out with entity @s data
scoreboard players operation #mt bw.v = @s bw.team
execute if score @s bw.pool matches 1 if score #pool bw.v matches 5 as @a[tag=bw.in,scores={bw.state=1},distance=..20] if score @s bw.team = #mt bw.v run effect give @s regeneration 6 0 true
execute if score @s bw.trcd matches 1.. run return run scoreboard players remove @s bw.trcd 1
execute unless score @s bw.tr1 matches 1.. run return 0
tag @a remove bw.intr
execute as @a[tag=bw.in,scores={bw.state=1,bw.milk=0},distance=..12] unless score @s bw.team = #mt bw.v run tag @s add bw.intr
execute if entity @a[tag=bw.intr] run function bw:base/trap
