playsound minecraft:entity.zombie.attack_wooden_door hostile @a ~ ~ ~ .5 .8
execute if entity @e[type=minecraft:item_display,tag=wl.dev,distance=..0.4] as @e[type=minecraft:item_display,tag=wl.dev,distance=..0.4,limit=1] at @s run return run function wl:dev/hurt
execute unless entity @e[type=minecraft:item_display,tag=wl.crack,distance=..0.4] run function wl:mob/crack_new
execute as @e[type=minecraft:item_display,tag=wl.crack,distance=..0.4,limit=1] run function wl:mob/crack_hit
