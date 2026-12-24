scoreboard players set #hunter wl.v 3
tellraw @a[distance=..140] {"text": "The helicopter was shot down!", "color": "gold"}
scoreboard players set #xp wl.v 150
execute as @a[distance=..64,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:hunter/thanks
