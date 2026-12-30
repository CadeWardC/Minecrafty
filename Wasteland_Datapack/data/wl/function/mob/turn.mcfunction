scoreboard players add #turns wl.v 1
execute if score #turns wl.v matches 10.. run scoreboard players set #turns wl.v 0
scoreboard players operation @s wl.turn = #turns wl.v
