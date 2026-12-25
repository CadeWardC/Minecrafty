# whoever steers a gadget is not where their body is
execute as @a[tag=!wl.remote] at @s run function wl:haven/player
execute as @e[type=minecraft:marker,tag=wl.haven] at @s if entity @a[distance=..64] run function wl:haven/look
