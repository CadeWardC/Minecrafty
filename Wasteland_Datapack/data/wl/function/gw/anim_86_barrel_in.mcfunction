execute as @a[distance=..12] if score @s wl.gid = #g wl.v run swing @s mainhand
playsound minecraft:item.armor.equip_iron block @a ~ ~ ~ .8 1.08
execute positioned ^-0.5 ^0.04 ^0.51 run particle minecraft:crit ~ ~ ~ .06 .06 .06 .15 5
