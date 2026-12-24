scoreboard players set @s wl.acc 0
scoreboard players operation #d wl.v = #to wl.v
scoreboard players operation #d wl.v -= @s wl.spd
execute if score #d wl.v matches 16.. run scoreboard players set #d wl.v 16
execute if score #d wl.v matches ..-16 run scoreboard players set #d wl.v -16
scoreboard players operation @s wl.spd += #d wl.v
