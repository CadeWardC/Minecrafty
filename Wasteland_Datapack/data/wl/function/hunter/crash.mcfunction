kill @s
scoreboard players set #hunter wl.v 0
particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 0 1 force
playsound wl:boom hostile @a ~ ~ ~ 4
execute as @a[distance=..4,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run damage @s 8 wl:blast
execute as @e[type=#wl:hostile,tag=!wl.pet,distance=..5] run damage @s 30 wl:blast
loot spawn ~ ~1 ~ loot wl:cache/hunter
