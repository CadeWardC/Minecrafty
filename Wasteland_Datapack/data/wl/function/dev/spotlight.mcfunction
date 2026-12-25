execute if entity @s[tag=!wl.on] run return 0
scoreboard players set @s wl.pw 2
execute positioned ^ ^ ^8 run effect give @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.tread,distance=..7] minecraft:slowness 2 1 true
execute positioned ^ ^ ^8 as @e[type=minecraft:zombie,tag=wl.asleep,distance=..7] at @s run function wl:mob/wake
