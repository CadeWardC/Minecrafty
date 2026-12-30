scoreboard players set @s wl.stage 2
playsound minecraft:event.raid.horn hostile @a ~ ~ ~ 60 1.1
tellraw @a[distance=..60] [{"text": "The horn! More of them are coming.", "color": "dark_red"}]
execute at @e[type=minecraft:marker,tag=wl.p_gunhelp,distance=..44] run function wl:spawn/bandit
execute at @e[type=minecraft:marker,tag=wl.p_gunhelp,distance=..44,limit=3] run function wl:spawn/swordsman
tag @e[type=minecraft:skeleton,tag=wl.foe,distance=..54] add wl.camper
execute as @e[type=minecraft:skeleton,tag=wl.camper,tag=!wl.gunpost,distance=..54] run attribute @s minecraft:follow_range base set 64
