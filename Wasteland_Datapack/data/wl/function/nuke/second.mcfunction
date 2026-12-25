scoreboard players add #rad wl.v 1
execute if score #rad wl.v matches 2.. run scoreboard players set #rad wl.v 0
execute as @e[type=minecraft:marker,tag=wl.leak] at @s run function wl:rad/leak
execute as @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe] at @s run function wl:rad/player
execute if score #bk wl.v matches 1 as @a[predicate=wl:overworld] at @s run function wl:bunker/near with storage wl:pw b
