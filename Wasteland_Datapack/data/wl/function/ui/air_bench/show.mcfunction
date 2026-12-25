scoreboard players operation @s wl.made = #r wl.v
item replace block ~ ~ ~ container.17 with minecraft:air
execute if score #r wl.v matches 98 run function wl:ui/air_bench/show_98
execute if score #r wl.v matches -100 run function wl:ui/air_bench/more_98
execute if score #r wl.v matches 99 run function wl:ui/air_bench/show_99
execute if score #r wl.v matches -101 run function wl:ui/air_bench/more_99
execute if score #r wl.v matches 100 run function wl:ui/air_bench/show_100
execute if score #r wl.v matches -102 run function wl:ui/air_bench/more_100
execute if score #r wl.v matches 101 run function wl:ui/air_bench/show_101
execute if score #r wl.v matches -103 run function wl:ui/air_bench/more_101
