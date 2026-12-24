playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ .6 1.5
particle minecraft:block{block_state:"minecraft:cobblestone"} ~ ~ ~ .4 .4 .4 .1 40
execute positioned ~ ~-.9 ~ as @a[distance=..2,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run damage @s 8 wl:rock
scoreboard players set #pow wl.v 16
scoreboard players set #dug wl.v 0
execute if score #grief wl.v matches 1 run function wl:mob/try
kill @s
