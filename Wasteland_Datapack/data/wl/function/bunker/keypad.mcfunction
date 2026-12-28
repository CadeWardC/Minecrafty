execute store result score @s wl.mode run random value 1000..9999
execute if score #bk wl.v matches 2 run scoreboard players operation @s wl.mode = #bk_code wl.v
