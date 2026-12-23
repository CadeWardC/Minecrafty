execute if entity @e[type=minecraft:pig,tag=wl.me,tag=wl.heli,distance=..8] run return run title @a[tag=wl.who] actionbar {"text": "Space up, Ctrl down, W to fly where you look, S back, sneak to jump out", "color": "yellow"}
execute if entity @e[type=minecraft:pig,tag=wl.me,tag=wl.plane,distance=..8] run return run title @a[tag=wl.who] actionbar {"text": "Hold W, then look up or press Space to take off. It flies where you look, S slows down", "color": "yellow"}
title @a[tag=wl.who] actionbar {"text": "W and S to drive, steer by looking or with A and D, sneak to get out", "color": "yellow"}
