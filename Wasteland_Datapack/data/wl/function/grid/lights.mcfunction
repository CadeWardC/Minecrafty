scoreboard players operation #odd wl.v = #beat wl.v
scoreboard players operation #odd wl.v %= #2 wl.v
execute if score #odd wl.v matches 0 as @a[distance=..110] at @s run fill ~-15 ~-10 ~-15 ~16 ~21 ~16 minecraft:waxed_weathered_copper_bulb[lit=true] replace minecraft:waxed_weathered_copper_bulb[lit=false]
