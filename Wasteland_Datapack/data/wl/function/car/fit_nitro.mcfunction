execute if entity @s[tag=wl.t_miner] run return run title @a[tag=wl.who] actionbar {"text": "Nitro does not fit the Drill Rig", "color": "yellow"}
execute if entity @s[tag=wl.t_heli] run return run title @a[tag=wl.who] actionbar {"text": "Nitro does not fit the Scout Helicopter", "color": "yellow"}
execute if entity @s[tag=wl.t_chopper] run return run title @a[tag=wl.who] actionbar {"text": "Nitro does not fit the Transport Helicopter", "color": "yellow"}
execute if entity @s[tag=wl.t_plane] run return run title @a[tag=wl.who] actionbar {"text": "Nitro does not fit the Scrap Plane", "color": "yellow"}
execute if entity @s[tag=wl.t_cargo] run return run title @a[tag=wl.who] actionbar {"text": "Nitro does not fit the Cargo Plane", "color": "yellow"}
execute if entity @s[tag=wl.u_nitro] run return run title @a[tag=wl.who] actionbar {"text": "It already has that", "color": "yellow"}
tag @s add wl.u_nitro
clear @a[tag=wl.who,gamemode=!creative] *[minecraft:custom_data~{wl:"nitro"}] 1
scoreboard players set @s wl.nit 0
function wl:car/dress
tag @s add wl.awake
playsound minecraft:block.anvil.use block @a ~ ~ ~ .8 .9
title @a[tag=wl.who] actionbar {"text": "Nitro fitted", "color": "green"}
