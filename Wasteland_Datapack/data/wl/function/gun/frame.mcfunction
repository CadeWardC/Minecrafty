scoreboard players operation #was wl.v = @s wl.rf
execute unless score @s wl.rk matches 1 run scoreboard players add @s wl.rf 1
execute unless score @s wl.rk matches 1 if score @s wl.rf matches 10.. run scoreboard players set @s wl.rf 9
execute unless score @s wl.rk matches 1 if score @s wl.rf > @s wl.rl run scoreboard players operation @s wl.rf = @s wl.rl
# a shell comes up from below, again for every round
execute if score @s wl.rk matches 1 if score #was wl.v matches ..3 run scoreboard players add @s wl.rf 1
execute if score @s wl.rk matches 1 if score #was wl.v matches 4.. run scoreboard players operation @s wl.rf = @s wl.rl
execute if score @s wl.rk matches 1 if score #was wl.v matches 4.. run scoreboard players operation @s wl.rf /= #2 wl.v
execute if score @s wl.rk matches 1 if score #was wl.v matches 4.. run scoreboard players add @s wl.rf 4
execute if score @s wl.rk matches 1 if score @s wl.rf matches 10.. run scoreboard players set @s wl.rf 9
execute if score @s wl.rf = #was wl.v run return 0
function wl:gun/frame_show
