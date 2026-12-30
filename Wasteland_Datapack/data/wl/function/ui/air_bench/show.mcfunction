scoreboard players operation @s wl.made = #r wl.v
item replace block ~ ~ ~ container.17 with minecraft:air
execute if score #r wl.v matches 103 run function wl:ui/air_bench/show_103
execute if score #r wl.v matches -105 run function wl:ui/air_bench/more_103
execute if score #r wl.v matches 104 run function wl:ui/air_bench/show_104
execute if score #r wl.v matches -106 run function wl:ui/air_bench/more_104
execute if score #r wl.v matches 105 run function wl:ui/air_bench/show_105
execute if score #r wl.v matches -107 run function wl:ui/air_bench/more_105
execute if score #r wl.v matches 106 run function wl:ui/air_bench/show_106
execute if score #r wl.v matches -108 run function wl:ui/air_bench/more_106
