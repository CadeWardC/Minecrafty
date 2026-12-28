scoreboard players add #rock wl.v 1
execute if score #rock wl.v matches 8.. run scoreboard players set #rock wl.v 0
execute if score #rock wl.v matches 0 run return run function wl:oil/pose_0
execute if score #rock wl.v matches 1 run return run function wl:oil/pose_1
execute if score #rock wl.v matches 2 run return run function wl:oil/pose_2
execute if score #rock wl.v matches 3 run return run function wl:oil/pose_3
execute if score #rock wl.v matches 4 run return run function wl:oil/pose_4
execute if score #rock wl.v matches 5 run return run function wl:oil/pose_5
execute if score #rock wl.v matches 6 run return run function wl:oil/pose_6
execute if score #rock wl.v matches 7 run return run function wl:oil/pose_7
