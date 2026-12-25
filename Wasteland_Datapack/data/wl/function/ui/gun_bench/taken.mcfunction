execute if score @s wl.made matches ..-2 run function wl:ui/who {uk:"more"}
execute if score @s wl.made matches 0.. run function wl:ui/who {uk:"made"}
scoreboard players operation #r wl.v = @s wl.made
scoreboard players set @s wl.made -1
execute if score #took wl.v matches 0 run return 0
execute if score #r wl.v matches 83 run return run function wl:ui/gun_bench/build_83
execute if score #r wl.v matches 84 run return run function wl:ui/gun_bench/build_84
execute if score #r wl.v matches 85 run return run function wl:ui/gun_bench/build_85
execute if score #r wl.v matches 86 run return run function wl:ui/gun_bench/build_86
execute if score #r wl.v matches 87 run return run function wl:ui/gun_bench/build_87
execute if score #r wl.v matches 88 run return run function wl:ui/gun_bench/build_88
execute if score #r wl.v matches 89 run return run function wl:ui/gun_bench/build_89
execute if score #r wl.v matches 90 run return run function wl:ui/gun_bench/build_90
