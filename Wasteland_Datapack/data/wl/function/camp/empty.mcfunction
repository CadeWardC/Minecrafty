execute if entity @a[distance=..44] run return 0
execute if entity @e[type=minecraft:item_display,tag=wl.d_turret,distance=..44] run return 0
execute store result score #now wl.v run time query gametime
execute if score #now wl.v < @s wl.left run return 0
scoreboard players set @s wl.stage 0
