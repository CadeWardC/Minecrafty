execute as @a[distance=..12] if score @s wl.gid = #g wl.v run swing @s mainhand
playsound minecraft:item.armor.equip_iron block @a ~ ~ ~ .8 1.24
execute positioned ^-0.12 ^-0.3 ^0.53 run particle minecraft:crit ~ ~ ~ .06 .06 .06 .15 5
