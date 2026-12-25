scoreboard players add @s wl.nolamp 1
execute if score @s wl.nolamp matches 2.. run scoreboard players set @s wl.nolamp 0
playsound minecraft:block.lever.click player @a ~ ~ ~ .5 1.6
execute if score @s wl.nolamp matches 1 run return run title @s actionbar {"text": "Light off", "color": "gray"}
title @s actionbar {"text": "Light on", "color": "yellow"}
