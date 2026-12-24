scoreboard players set #cid wl.v 0
execute as @e[type=minecraft:marker,tag=wl.end,distance=..0.4] if score @s wl.to = #from wl.v run scoreboard players operation #cid wl.v = @s wl.id
execute if score #cid wl.v matches 1.. run return run function wl:power/take_down
execute unless entity @e[type=minecraft:item_display,tag=wl.other,distance=..16.01] run return run title @a[tag=wl.who] actionbar {"text": "Too far. A cable reaches 16 blocks, use a pole", "color": "red"}
scoreboard players set @a[tag=wl.who] wl.from 0
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"cable"}] 1
function wl:power/draw
playsound minecraft:block.anvil.use block @a ~ ~ ~ .4 1.8
title @a[tag=wl.who] actionbar {"text": "Connected", "color": "green"}
function wl:power/again
