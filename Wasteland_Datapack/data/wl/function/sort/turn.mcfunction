scoreboard players add @s wl.face 1
execute if score @s wl.face matches 4.. run scoreboard players set @s wl.face 0
execute if score @s wl.face matches 0 run rotate @s 0 0
execute if score @s wl.face matches 1 run rotate @s 90 0
execute if score @s wl.face matches 2 run rotate @s 180 0
execute if score @s wl.face matches 3 run rotate @s 270 0
playsound minecraft:block.lever.click block @a ~ ~ ~ .6 1.4
execute if entity @s[tag=!wl.on] run return run title @a[tag=wl.who] actionbar {"text": "Turned it. It needs power: 10 W", "color": "yellow"}
title @a[tag=wl.who] actionbar {"text": "Turned it. Things come out of the yellow side", "color": "green"}
