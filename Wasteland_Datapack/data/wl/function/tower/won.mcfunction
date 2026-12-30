scoreboard players set @s wl.f7 9
scoreboard players set @s wl.stage 2
execute store result score @s wl.left run time query gametime
scoreboard players add @s wl.left 144000
execute at @e[type=minecraft:marker,tag=wl.p_tower_top,distance=..70] run setblock ~ ~ ~ minecraft:barrel[facing=up]{LootTable:"wl:cache/tower_top"}
title @a[distance=..70] times 10 60 20
title @a[distance=..70] subtitle {"text": "What it guarded stands at its throne", "color": "gray"}
title @a[distance=..70] title {"text": "The tower is yours", "color": "gold"}
scoreboard players set #xp wl.v 400
execute as @a[distance=..70,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] at @s run function wl:skill/gain_gunplay
