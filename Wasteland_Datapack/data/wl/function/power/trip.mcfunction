scoreboard players set @s wl.hold 20
execute positioned ~1 ~ ~ as @e[type=minecraft:item_display,tag=wl.d_tripwire,scores={wl.hold=..19},distance=..0.4] at @s run function wl:power/trip
execute positioned ~-1 ~ ~ as @e[type=minecraft:item_display,tag=wl.d_tripwire,scores={wl.hold=..19},distance=..0.4] at @s run function wl:power/trip
execute positioned ~ ~1 ~ as @e[type=minecraft:item_display,tag=wl.d_tripwire,scores={wl.hold=..19},distance=..0.4] at @s run function wl:power/trip
execute positioned ~ ~-1 ~ as @e[type=minecraft:item_display,tag=wl.d_tripwire,scores={wl.hold=..19},distance=..0.4] at @s run function wl:power/trip
execute positioned ~ ~ ~1 as @e[type=minecraft:item_display,tag=wl.d_tripwire,scores={wl.hold=..19},distance=..0.4] at @s run function wl:power/trip
execute positioned ~ ~ ~-1 as @e[type=minecraft:item_display,tag=wl.d_tripwire,scores={wl.hold=..19},distance=..0.4] at @s run function wl:power/trip
