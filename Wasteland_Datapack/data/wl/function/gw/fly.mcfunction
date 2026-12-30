execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gwg,distance=..1.9] run data merge entity @s {teleport_duration:5,start_interpolation:0,interpolation_duration:5,transformation:{scale:[.35f,.35f,.35f]}}
execute as @a[distance=..12] if score @s wl.gid = #g wl.v run tag @s add wl.gwto
execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gwg,distance=..1.9] at @a[tag=wl.gwto,limit=1] anchored eyes positioned ^ ^-.35 ^.4 run tp @s ~ ~ ~
tag @a[tag=wl.gwto] remove wl.gwto
playsound minecraft:entity.item.pickup block @a ~ ~ ~ .6 .8
