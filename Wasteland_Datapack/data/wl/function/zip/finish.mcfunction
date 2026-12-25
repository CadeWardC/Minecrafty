scoreboard players set #cid wl.v 0
execute as @e[type=minecraft:marker,tag=wl.ze,distance=..0.4] if score @s wl.to = #from wl.v run scoreboard players operation #cid wl.v = @s wl.id
execute if score #cid wl.v matches 1.. run return run function wl:zip/take_down
execute unless entity @e[type=minecraft:item_display,tag=wl.other,distance=..48.01] run return run title @a[tag=wl.who] actionbar {"text": "Too far. A zip line reaches 48 blocks", "color": "red"}
scoreboard players set @a[tag=wl.who] wl.zf 0
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"zip_line"}] 1
scoreboard players set #zip wl.v 1
function wl:power/draw
scoreboard players set #zip wl.v 0
playsound minecraft:block.anvil.use player @a ~ ~ ~ .4 1.8
title @a[tag=wl.who] actionbar {"text": "The zip line hangs. Tap the higher pole with an empty hand to ride", "color": "green"}
