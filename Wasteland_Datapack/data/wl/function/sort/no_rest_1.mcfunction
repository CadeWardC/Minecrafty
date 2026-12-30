scoreboard players set @s wl.s1 0
execute if data entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[{s:1}] run scoreboard players set @s wl.s1 1
