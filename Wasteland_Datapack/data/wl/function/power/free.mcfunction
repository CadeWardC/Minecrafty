execute as @e[type=#wl:diggers,tag=wl.z,tag=!wl.tank,tag=wl.tread,distance=..1.4,limit=1,sort=nearest] run data modify entity @s PersistenceRequired set value 0b
tag @e[type=#wl:diggers,tag=wl.z,tag=!wl.tank,tag=wl.tread,distance=..1.4,limit=1,sort=nearest] remove wl.tread
