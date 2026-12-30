# and forward
execute positioned ^0.170 ^-0.140 ^0.660 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute as @a[distance=..12] if score @s wl.gid = #g wl.v run swing @s mainhand
playsound minecraft:block.iron_trapdoor.close block @a ~ ~ ~ .7 1.9
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1.2
