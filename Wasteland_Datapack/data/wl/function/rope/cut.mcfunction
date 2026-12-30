execute as @a[tag=wl.rp] run title @s actionbar {"text": "The rope is off", "color": "green"}
execute at @a[tag=wl.rp] run playsound minecraft:item.lead.untied hostile @a ~ ~ ~ 1 1
tag @a[tag=wl.rp] remove wl.roped
execute as @e[type=minecraft:zombie,tag=wl.rz] run function wl:rope/idle
kill @s
