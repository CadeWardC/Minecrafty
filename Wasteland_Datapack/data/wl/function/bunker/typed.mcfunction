scoreboard players operation #pin wl.v = @s wl.pin
scoreboard players set @s wl.pin 0
tag @s add wl.who
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_keypad,tag=!wl.on,distance=..7,sort=nearest,limit=1] at @s run function wl:bunker/try
tag @s remove wl.who
