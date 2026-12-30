# the bolt goes back
execute positioned ^0.400 ^0.020 ^0.660 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute as @a[distance=..12] if score @s wl.gid = #g wl.v run swing @s mainhand
playsound minecraft:block.piston.contract block @a ~ ~ ~ .35 1.9
playsound minecraft:block.iron_trapdoor.open block @a ~ ~ ~ .6 1.7
