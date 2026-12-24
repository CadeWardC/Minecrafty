scoreboard players operation #m wl.v = @s wl.gunplay
scoreboard players operation #m wl.v *= #death wl.v
scoreboard players add #m wl.v 99
scoreboard players operation #m wl.v /= #100 wl.v
scoreboard players operation #sum wl.v += #m wl.v
scoreboard players operation @s wl.gunplay -= #m wl.v
scoreboard players set @s wl.gunplay_xp 0
