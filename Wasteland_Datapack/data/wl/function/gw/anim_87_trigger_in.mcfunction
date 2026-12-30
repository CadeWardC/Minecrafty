execute as @a[distance=..12] if score @s wl.gid = #g wl.v run swing @s mainhand
playsound minecraft:item.armor.equip_iron block @a ~ ~ ~ .8 1.16
execute positioned ^0.16 ^-0.24 ^0.52 run particle minecraft:crit ~ ~ ~ .06 .06 .06 .15 5
