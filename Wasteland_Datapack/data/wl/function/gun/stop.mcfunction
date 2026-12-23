scoreboard players set @s wl.rl 0
scoreboard players set @s wl.aimt 0
scoreboard players set @s wl.hud 0
execute if score @s wl.aim matches 1 run function wl:gun/aim_off
