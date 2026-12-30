scoreboard players operation @s wl.ls = #want wl.v
effect clear @s minecraft:levitation
effect clear @s minecraft:slow_falling
execute if score #want wl.v matches 1 run effect give @s minecraft:levitation infinite 4 true
execute if score #want wl.v matches 2 run effect give @s minecraft:slow_falling infinite 0 true
