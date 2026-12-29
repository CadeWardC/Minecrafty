# testing: Crashed Cargo Plane
execute store result score #diff wl.v run difficulty
execute if score #diff wl.v matches 0 run return run tellraw @s {"text": "Not on Peaceful", "color": "red"}
execute if entity @s[tag=wl.safe] run return run tellraw @s {"text": "Not in a safe zone", "color": "red"}
execute unless dimension minecraft:overworld run return run tellraw @s {"text": "Only in the Overworld", "color": "red"}
execute if score #drop wl.v matches 1 run function wl:drop/clear
execute if score #drop wl.v matches 2..3 run return run tellraw @s {"text": "There already is a supply drop", "color": "red"}
scoreboard players set #dkind wl.v 2
function wl:drop/close_by
execute store result storage wl:raid d.x int 1 run scoreboard players get #drop_x wl.v
execute store result storage wl:raid d.z int 1 run scoreboard players get #drop_z wl.v
function wl:drop/arrive with storage wl:raid d
