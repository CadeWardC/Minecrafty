execute as @e[type=minecraft:wolf,tag=wl.dog] at @s run function wl:beast/dog
execute as @e[type=minecraft:phantom,tag=wl.bird] at @s unless entity @a[distance=..80] run function wl:beast/gone
# a bird without its phantom falls apart
tag @e[type=minecraft:item_display,tag=wl.birdlook] add wl.lost
execute as @e[type=minecraft:phantom,tag=wl.bird] on passengers run tag @s remove wl.lost
kill @e[type=minecraft:item_display,tag=wl.birdlook,tag=wl.lost]
