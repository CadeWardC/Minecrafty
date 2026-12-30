execute if score @s wl.mt matches 1.. run return run particle minecraft:dust{color:[1,.5,.1],scale:2} ~ ~.2 ~ 3.1 .05 3.1 0 24
particle minecraft:explosion ~ ~.4 ~ 2.7 .1 2.7 0 18
particle minecraft:block{block_state:"minecraft:stone"} ~ ~.3 ~ 3.1 .2 3.1 .2 160
playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 3 .5
execute store result storage wl:boss d.n double 0.080 run scoreboard players get @s wl.max
# who jumps in time is fine
execute as @a[distance=..8,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] at @s unless block ~ ~-.3 ~ #wl:walk_through run function wl:boss/shaken
