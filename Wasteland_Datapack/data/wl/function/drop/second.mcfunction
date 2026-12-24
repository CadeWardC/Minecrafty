scoreboard players remove #drop_left wl.v 1
execute if score #drop wl.v matches 1 run function wl:drop/wait
execute if score #drop wl.v matches 3 as @e[type=minecraft:marker,tag=wl.drop] at @s run function wl:drop/lies
execute if score #drop wl.v matches 1..3 if score #drop_left wl.v matches ..0 run return run function wl:drop/over
execute if score #drop wl.v matches 4 if score #drop_left wl.v matches ..0 run function wl:drop/clear
