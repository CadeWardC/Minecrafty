execute if entity @s[tag=!wl.found] if entity @a[distance=..38] run function wl:haven/found
execute positioned ~-24 ~-24 ~-24 as @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.hunter,dx=47,dy=47,dz=47] at @s run function wl:haven/expel
execute as @e[type=minecraft:marker,tag=wl.post,distance=..40] at @s unless entity @e[type=minecraft:mannequin,tag=wl.person,distance=..1.5] run function wl:haven/person
execute as @e[type=minecraft:mannequin,tag=wl.person,distance=..40] at @s if entity @a[distance=..9] run rotate @s facing entity @p eyes
