execute if score @s wl.made matches ..-2 run function wl:ui/who {uk:"more"}
execute if score @s wl.made matches 0.. run function wl:ui/who {uk:"made"}
scoreboard players operation #r wl.v = @s wl.made
scoreboard players set @s wl.made -1
execute if score #took wl.v matches 0 run return 0
execute if score #r wl.v matches 101 run return run function wl:ui/air_bench/build_101
execute if score #r wl.v matches 102 run return run function wl:ui/air_bench/build_102
execute if score #r wl.v matches 103 run return run function wl:ui/air_bench/build_103
execute if score #r wl.v matches 104 run return run function wl:ui/air_bench/build_104
