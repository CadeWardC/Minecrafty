scoreboard players set @s wl.rate 0
execute if score #to wl.v matches ..0 run return run scoreboard players set @s wl.vy -80
execute if score @s wl.vy matches ..-1 run scoreboard players set @s wl.vy 0
