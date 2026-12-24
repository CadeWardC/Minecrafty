scoreboard players operation #n wl.v = @s wl.spd
scoreboard players operation #n wl.v *= #pull wl.v
scoreboard players operation #n wl.v /= #1000 wl.v
execute if score #n wl.v matches ..3 run scoreboard players set #n wl.v 4
