$data remove entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[{k:"$(k)"}]
execute if score #was wl.v matches 0 if score @s wl.s0 matches 1 run function wl:sort/no_rest_0
execute if score #was wl.v matches 1 if score @s wl.s1 matches 1 run function wl:sort/no_rest_1
execute if score #was wl.v matches 2 if score @s wl.s2 matches 1 run function wl:sort/no_rest_2
execute if score #was wl.v matches 3 if score @s wl.s3 matches 1 run function wl:sort/no_rest_3
execute if score #was wl.v matches 0 run data modify storage wl:sort msg set value {"text": "South: taken off", "color": "yellow"}
execute if score #was wl.v matches 1 run data modify storage wl:sort msg set value {"text": "West: taken off", "color": "yellow"}
execute if score #was wl.v matches 2 run data modify storage wl:sort msg set value {"text": "North: taken off", "color": "yellow"}
execute if score #was wl.v matches 3 run data modify storage wl:sort msg set value {"text": "East: taken off", "color": "yellow"}
