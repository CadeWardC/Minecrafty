execute as @e[type=minecraft:ravager,tag=wl.hunter,distance=..16,limit=1] at @s run function wl:hunter/away
kill @s
scoreboard players set #hunter wl.v 0
