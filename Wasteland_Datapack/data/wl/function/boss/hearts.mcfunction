attribute @s minecraft:max_health modifier remove wl:hearts
execute if score @s wl.hearts matches 1 run attribute @s minecraft:max_health modifier add wl:hearts 4 add_value
execute if score @s wl.hearts matches 2 run attribute @s minecraft:max_health modifier add wl:hearts 8 add_value
execute if score @s wl.hearts matches 3 run attribute @s minecraft:max_health modifier add wl:hearts 12 add_value
execute if score @s wl.hearts matches 4 run attribute @s minecraft:max_health modifier add wl:hearts 16 add_value
execute if score @s wl.hearts matches 5 run attribute @s minecraft:max_health modifier add wl:hearts 20 add_value
