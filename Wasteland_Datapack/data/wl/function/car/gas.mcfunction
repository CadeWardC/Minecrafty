execute if score @s wl.spd matches ..-1 run scoreboard players operation @s wl.spd += #brake wl.v
execute if score @s wl.spd matches 0.. if score @s wl.spd < #max wl.v run scoreboard players operation @s wl.spd += #accel wl.v
