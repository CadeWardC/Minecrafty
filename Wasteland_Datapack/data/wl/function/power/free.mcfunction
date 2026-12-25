function wl:power/mine
execute as @e[type=#wl:diggers,tag=wl.mz,distance=..1.4,limit=1] run data modify entity @s PersistenceRequired set value 0b
tag @e[type=#wl:diggers,tag=wl.mz,distance=..1.4,limit=1] remove wl.tread
