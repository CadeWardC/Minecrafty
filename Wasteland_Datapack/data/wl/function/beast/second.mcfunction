scoreboard players add #wild wl.v 1
execute if score #wild wl.v matches ..44 run return 0
scoreboard players set #wild wl.v 0
execute store result score #n wl.v run gamerule spawn_mobs
execute if score #n wl.v matches 0 run return 0
execute as @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,predicate=wl:overworld] at @s run function wl:beast/maybe
