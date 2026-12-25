scoreboard players set #seen wl.v 0
execute on target if entity @s[type=minecraft:bat,tag=wl.lure] run scoreboard players set #seen wl.v 1
execute if score #seen wl.v matches 1 run return 0
attribute @s minecraft:follow_range base set 64
damage @s 0.01 wl:nudge by @e[type=minecraft:bat,tag=wl.lure,limit=1,sort=nearest]
