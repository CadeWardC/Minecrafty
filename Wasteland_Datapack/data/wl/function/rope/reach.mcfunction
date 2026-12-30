$execute at @e[type=minecraft:zombie,tag=wl.rz,limit=1] as @a[tag=wl.rp,distance=$(a)..$(b)] at @s facing entity @e[type=minecraft:zombie,tag=wl.rz,limit=1] feet run function wl:rope/drag
$execute at @e[type=minecraft:zombie,tag=wl.rz,limit=1] as @a[tag=wl.rp,distance=$(b)..] at @s facing entity @e[type=minecraft:zombie,tag=wl.rz,limit=1] feet run function wl:rope/drag_hard
