# testing: sends the helicopter after you, in Creative too
execute store result score #diff wl.v run difficulty
execute if score #diff wl.v matches 0 run return run tellraw @s {"text": "Not on Peaceful", "color": "red"}
execute if entity @s[tag=wl.safe] run return run tellraw @s {"text": "Not in a safe zone", "color": "red"}
execute unless dimension minecraft:overworld run return run tellraw @s {"text": "Only in the Overworld", "color": "red"}
tag @a remove wl.htest
tag @s add wl.htest
function wl:hunter/call
