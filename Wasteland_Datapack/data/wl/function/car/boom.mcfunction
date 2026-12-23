execute if entity @s[tag=wl.boomed] run return run scoreboard players set @s wl.hp 0
tag @s add wl.boomed
tag @s add wl.dead
scoreboard players set @s wl.hp 0
scoreboard players set @s wl.spd 0
playsound wl:boom block @a ~ ~ ~ 4
particle minecraft:explosion_emitter ~ ~1 ~ 1 .5 1 0 3
particle minecraft:large_smoke ~ ~1 ~ 1.5 1 1.5 .05 60
execute as @e[tag=wl.me,tag=wl.seat,distance=..12] on passengers run damage @s 14 wl:wreck
