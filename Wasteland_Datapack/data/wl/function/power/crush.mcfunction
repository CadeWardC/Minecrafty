scoreboard players add @s wl.busy 1
execute unless score @s wl.busy matches 2 run playsound minecraft:block.grindstone.use block @a ~ ~ ~ .5 .6
execute if score @s wl.busy matches ..2 run return 0
scoreboard players set @s wl.busy 0
execute if score @s wl.job matches 0 run return run function wl:power/out_0
execute if score @s wl.job matches 1 run return run function wl:power/out_1
execute if score @s wl.job matches 2 run return run function wl:power/out_2
execute if score @s wl.job matches 3 run return run function wl:power/out_3
execute if score @s wl.job matches 4 run return run function wl:power/out_4
execute if score @s wl.job matches 5 run return run function wl:power/out_5
execute if score @s wl.job matches 6 run return run function wl:power/out_6
execute if score @s wl.job matches 7 run return run function wl:power/out_7
