scoreboard players set @s wl.f4 9
execute at @e[type=minecraft:marker,tag=wl.p_tower_door,distance=..70,scores={wl.fl=4}] run setblock ~ ~ ~ minecraft:air destroy
execute at @e[type=minecraft:marker,tag=wl.p_tower_loot,distance=..70,scores={wl.fl=4}] run setblock ~ ~ ~ minecraft:barrel[facing=up]{LootTable:"wl:cache/tower"}
execute at @e[type=minecraft:marker,tag=wl.p_tower_door,distance=..70,scores={wl.fl=4},limit=1] run playsound minecraft:block.iron_door.open block @a ~ ~ ~ 3 .6
title @a[distance=..60,tag=wl.towered] times 5 40 10
title @a[distance=..60,tag=wl.towered] subtitle {"text": "The stairs are open, and there is a barrel for you", "color": "gray"}
title @a[distance=..60,tag=wl.towered] title {"text": "Floor 5 is clear", "color": "gold"}
scoreboard players set #xp wl.v 60
execute as @a[distance=..60,tag=wl.towered,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] at @s run function wl:skill/gain_gunplay
