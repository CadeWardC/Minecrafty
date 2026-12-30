execute if entity @s[tag=wl.r_butcher] run function wl:spawn/butcher
execute if entity @s[tag=wl.r_brood] run function wl:spawn/brood
execute if entity @s[tag=wl.r_jugger] run function wl:spawn/jugger
execute if entity @s[tag=wl.r_storm] run function wl:spawn/storm
execute if entity @s[tag=wl.r_overlord] run function wl:spawn/overlord
scoreboard players add #summoned wl.v 1
tag @e[type=minecraft:zombie,tag=wl.boss,distance=..3] add wl.called
particle minecraft:sonic_boom ~ ~1 ~
execute if entity @a[distance=..64,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run tag @p[distance=..64,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] add wl.hunted
execute as @e[type=minecraft:zombie,tag=wl.called,distance=..3] run function wl:horde/hunt
tag @a[tag=wl.hunted] remove wl.hunted
kill @s
