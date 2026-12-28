scoreboard players operation #was wl.v = @s wl.back
scoreboard players set @s wl.back 1
execute if score #was wl.v matches 1 run scoreboard players set @s wl.back 0
