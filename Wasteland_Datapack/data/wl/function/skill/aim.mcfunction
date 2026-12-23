scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= @s wl.gunplay
scoreboard players add #m wl.v 1000
scoreboard players operation #dmg wl.v *= #m wl.v
scoreboard players operation #dmg wl.v /= #1000 wl.v
scoreboard players set #m wl.v -10
scoreboard players operation #m wl.v *= @s wl.gunplay
scoreboard players add #m wl.v 1000
scoreboard players operation #hip wl.v *= #m wl.v
scoreboard players operation #hip wl.v /= #1000 wl.v
scoreboard players set #m wl.v -10
scoreboard players operation #m wl.v *= @s wl.gunplay
scoreboard players add #m wl.v 1000
scoreboard players operation #rec wl.v *= #m wl.v
scoreboard players operation #rec wl.v /= #1000 wl.v
