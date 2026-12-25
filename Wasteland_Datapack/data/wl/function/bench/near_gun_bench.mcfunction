execute if entity @e[type=interaction,tag=wl.bench,tag=!wl.b,distance=..8] run return run scoreboard players set #near wl.v 1
execute if entity @e[type=item_display,tag=wl.d_power_bench,distance=..8] run return run scoreboard players set #near wl.v 1
title @s actionbar {"text": "You need to be next to a gunsmithing bench", "color": "red"}
