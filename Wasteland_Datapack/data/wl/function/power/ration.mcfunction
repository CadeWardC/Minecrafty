scoreboard players set #used wl.v 0
scoreboard players set #fed_guard wl.v 0
scoreboard players set #fed_light wl.v 0
scoreboard players set #fed_work wl.v 0
execute if score #mode wl.v matches 0 run function wl:power/ration_0
execute if score #mode wl.v matches 1 run function wl:power/ration_1
execute if score #mode wl.v matches 2 run function wl:power/ration_2
