scoreboard players set #in wl.v 0
execute on vehicle if entity @s[tag=wl.seat] run scoreboard players set #in wl.v 1
execute if score #in wl.v matches 0 run function wl:car/left
