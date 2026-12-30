execute unless score @s wl.stage matches 0.. run function wl:tower/new
execute store result score #diff wl.v run difficulty
execute if score #diff wl.v matches 0 run return 0
execute if score @s wl.stage matches 2 run return run function wl:tower/empty
execute as @a[distance=..26,tag=!wl.towered,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:tower/hello
tag @a[distance=54..] remove wl.towered
tag @s add wl.this
execute unless score @s wl.f0 matches 9 run function wl:tower/floor_0
execute unless score @s wl.f1 matches 9 run function wl:tower/floor_1
execute unless score @s wl.f2 matches 9 run function wl:tower/floor_2
execute unless score @s wl.f3 matches 9 run function wl:tower/floor_3
execute unless score @s wl.f4 matches 9 run function wl:tower/floor_4
execute unless score @s wl.f5 matches 9 run function wl:tower/floor_5
execute unless score @s wl.f6 matches 9 run function wl:tower/floor_6
execute unless score @s wl.f7 matches 9 run function wl:tower/floor_7
tag @s remove wl.this
