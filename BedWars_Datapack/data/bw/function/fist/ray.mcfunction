execute if block ~ ~ ~ #bw:fist unless block ~ ~ ~ #minecraft:beds run return run tag @s add bw.fist
# Beds are 9/16 high: looking over one must not count
execute if block ~ ~ ~ #minecraft:beds if block ~ ~0.4375 ~ #minecraft:beds run return run tag @s add bw.fist
execute unless block ~ ~ ~ #bw:see_through run return 0
scoreboard players remove #ray bw.v 1
execute if score #ray bw.v matches 1.. positioned ^ ^ ^0.125 run function bw:fist/ray
