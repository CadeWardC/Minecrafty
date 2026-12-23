execute store result score #diff wl.v run difficulty
execute if score #diff wl.v matches 0 run return 0
execute unless entity @a[gamemode=!creative,gamemode=!spectator,predicate=wl:overworld] run return 0
scoreboard players remove #horde wl.v 1
execute if score #horde wl.v matches 1.. run return 0
execute store result score #horde wl.v run random value 600..1200
execute as @r[gamemode=!creative,gamemode=!spectator,predicate=wl:overworld] at @s run function wl:horde/start
