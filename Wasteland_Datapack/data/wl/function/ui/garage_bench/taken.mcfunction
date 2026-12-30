execute if score @s wl.made matches ..-2 run function wl:ui/who {uk:"more"}
execute if score @s wl.made matches 0.. run function wl:ui/who {uk:"made"}
scoreboard players operation #r wl.v = @s wl.made
scoreboard players set @s wl.made -1
execute if score #took wl.v matches 0 run return 0
execute if score #r wl.v matches 92 run return run function wl:ui/garage_bench/build_92
execute if score #r wl.v matches 93 run return run function wl:ui/garage_bench/build_93
execute if score #r wl.v matches 94 run return run function wl:ui/garage_bench/build_94
execute if score #r wl.v matches 95 run return run function wl:ui/garage_bench/build_95
execute if score #r wl.v matches 96 run return run function wl:ui/garage_bench/build_96
execute if score #r wl.v matches 97 run return run function wl:ui/garage_bench/build_97
execute if score #r wl.v matches 98 run return run function wl:ui/garage_bench/build_98
execute if score #r wl.v matches 99 run return run function wl:ui/garage_bench/build_99
execute if score #r wl.v matches 100 run return run function wl:ui/garage_bench/build_100
execute if score #r wl.v matches 101 run return run function wl:ui/garage_bench/build_101
execute if score #r wl.v matches 102 run return run function wl:ui/garage_bench/build_102
