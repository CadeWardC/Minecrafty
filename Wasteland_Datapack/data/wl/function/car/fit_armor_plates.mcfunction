execute if entity @s[tag=wl.t_bike] run return run title @a[tag=wl.who] actionbar {"text": "Armor Plates does not fit the Dirt Bike", "color": "yellow"}
execute if entity @s[tag=wl.t_ebike] run return run title @a[tag=wl.who] actionbar {"text": "Armor Plates does not fit the Electric Dirt Bike", "color": "yellow"}
execute if entity @s[tag=wl.t_heli] run return run title @a[tag=wl.who] actionbar {"text": "Armor Plates does not fit the Scout Helicopter", "color": "yellow"}
execute if entity @s[tag=wl.t_chopper] run return run title @a[tag=wl.who] actionbar {"text": "Armor Plates does not fit the Transport Helicopter", "color": "yellow"}
execute if entity @s[tag=wl.t_plane] run return run title @a[tag=wl.who] actionbar {"text": "Armor Plates does not fit the Scrap Plane", "color": "yellow"}
execute if entity @s[tag=wl.t_cargo] run return run title @a[tag=wl.who] actionbar {"text": "Armor Plates does not fit the Cargo Plane", "color": "yellow"}
execute if entity @s[tag=wl.u_armor_plates] run return run title @a[tag=wl.who] actionbar {"text": "It already has that", "color": "yellow"}
tag @s add wl.u_armor_plates
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"armor_plates"}] 1
function wl:car/plate_up
function wl:car/dress
tag @s add wl.awake
playsound minecraft:block.anvil.use block @a ~ ~ ~ .8 .9
title @a[tag=wl.who] actionbar {"text": "Armor Plates fitted", "color": "green"}
