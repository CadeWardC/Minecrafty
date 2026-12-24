scoreboard players operation #m wl.v = @s wl.driving
scoreboard players operation #m wl.v *= #death wl.v
scoreboard players add #m wl.v 99
scoreboard players operation #m wl.v /= #100 wl.v
scoreboard players operation #sum wl.v += #m wl.v
scoreboard players operation @s wl.driving -= #m wl.v
scoreboard players set @s wl.driving_xp 0
