scoreboard players set #m wl.v -6
scoreboard players operation #m wl.v *= @s wl.gunplay
scoreboard players add #m wl.v 1000
scoreboard players operation #reload wl.v *= #m wl.v
scoreboard players operation #reload wl.v /= #1000 wl.v
