tag @e[type=#wl:diggers,tag=wl.mz,distance=..4] remove wl.mz
scoreboard players operation #tid wl.v = @s wl.id
execute as @e[type=#wl:diggers,tag=wl.z,tag=!wl.tank,tag=wl.tread,distance=..1.4] if score @s wl.id = #tid wl.v run tag @s add wl.mz
execute unless entity @e[type=#wl:diggers,tag=wl.mz,distance=..1.4,limit=1] as @e[type=#wl:diggers,tag=wl.z,tag=!wl.tank,tag=wl.tread,distance=..0.7,limit=1,sort=nearest] unless score @s wl.id matches -2147483648.. run function wl:power/own
