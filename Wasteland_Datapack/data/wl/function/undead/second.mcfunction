function wl:night/clock
execute as @a[scores={wl.near=1..}] at @s run function wl:horde/wait
execute store result score #diff wl.v run difficulty
execute if score #diff wl.v matches 0 run return run function wl:beast/peace
execute unless entity @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,predicate=wl:overworld] run return 0
function wl:beast/second
# a few wander about by day too. They don't know where anybody is
scoreboard players add #stroll wl.v 1
execute if score #stroll wl.v matches 40.. if score #night wl.v matches 0 as @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,predicate=wl:overworld] at @s run function wl:horde/day
execute if score #stroll wl.v matches 40.. run scoreboard players set #stroll wl.v 0
scoreboard players remove #horde wl.v 1
execute if score #horde wl.v matches 1.. run return 0
execute store result score #horde wl.v run random value 600..1200
# one horde for every 4 players, each for people who are not close to each other
execute store result score #packs wl.v if entity @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,predicate=wl:overworld]
scoreboard players add #packs wl.v 3
scoreboard players set #share wl.v 4
scoreboard players operation #packs wl.v /= #share wl.v
function wl:horde/next
tag @a remove wl.horded
