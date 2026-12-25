execute if entity @e[type=item_display,tag=wl.d_chem,tag=wl.on,distance=..8] run return run scoreboard players set #near wl.v 1
title @s actionbar {"text": "You need to be next to a chemistry station with power", "color": "red"}
