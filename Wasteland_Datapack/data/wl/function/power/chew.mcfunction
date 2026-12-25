execute unless score #grief wl.v matches 1 run return 0
execute unless entity @e[type=minecraft:marker,tag=wl.bite,limit=1] run return 0
execute as @e[type=#wl:diggers,tag=!wl.tread,scores={wl.chase=1..}] at @s positioned ~-1.3 ~-0.5 ~-1.3 as @e[type=minecraft:marker,tag=wl.bite,dx=1.6,dy=1.6,dz=1.6,limit=1] at @s run function wl:power/bite
