scoreboard players operation #m wl.v = @s wl.scavenging
scoreboard players operation #m wl.v *= #death wl.v
scoreboard players add #m wl.v 99
scoreboard players operation #m wl.v /= #100 wl.v
scoreboard players operation #sum wl.v += #m wl.v
scoreboard players operation @s wl.scavenging -= #m wl.v
scoreboard players set @s wl.scavenging_xp 0
