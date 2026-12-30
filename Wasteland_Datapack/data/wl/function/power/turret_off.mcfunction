tag @s add wl.told
execute if block ~ ~ ~ minecraft:barrel run data modify block ~ ~ ~ CustomName set value {"text": "Auto Turret: NO POWER, needs 20 W", "color": "dark_red"}
execute as @e[type=minecraft:item_display,tag=wl.head,tag=!wl.shell,distance=..1.1,limit=1,sort=nearest] at @s run rotate @s ~ 30
