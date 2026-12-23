execute if score @s wl.spd matches -7..7 run return run scoreboard players set @s wl.spd 0
execute if score @s wl.spd matches 1.. run return run scoreboard players remove @s wl.spd 7
scoreboard players add @s wl.spd 7
