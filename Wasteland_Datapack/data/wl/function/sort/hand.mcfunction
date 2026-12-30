execute if score #st wl.v matches 1.. run return run function wl:sort/shut
execute if score @s wl.s0 matches 2 run function wl:sort/no_rest_0
execute if score @s wl.s1 matches 2 run function wl:sort/no_rest_1
execute if score @s wl.s2 matches 2 run function wl:sort/no_rest_2
execute if score @s wl.s3 matches 2 run function wl:sort/no_rest_3
execute if score #side wl.v matches 0 run scoreboard players set @s wl.s0 2
execute if score #side wl.v matches 1 run scoreboard players set @s wl.s1 2
execute if score #side wl.v matches 2 run scoreboard players set @s wl.s2 2
execute if score #side wl.v matches 3 run scoreboard players set @s wl.s3 2
execute if score #side wl.v matches 0 run data modify storage wl:sort msg set value {"text": "South: everything else goes out here", "color": "aqua"}
execute if score #side wl.v matches 1 run data modify storage wl:sort msg set value {"text": "West: everything else goes out here", "color": "aqua"}
execute if score #side wl.v matches 2 run data modify storage wl:sort msg set value {"text": "North: everything else goes out here", "color": "aqua"}
execute if score #side wl.v matches 3 run data modify storage wl:sort msg set value {"text": "East: everything else goes out here", "color": "aqua"}
