scoreboard players set #ok wl.v 0
execute store success score #ok wl.v run attribute @s minecraft:max_health modifier value get wl:hearts
execute if score #ok wl.v matches 0 run function wl:boss/hearts
