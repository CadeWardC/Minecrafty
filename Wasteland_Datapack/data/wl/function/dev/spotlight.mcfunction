execute if entity @s[tag=!wl.on] run return 0
scoreboard players set @s wl.pw 2
execute positioned ^ ^ ^8 run effect give @e[type=#wl:hostile,distance=..7] minecraft:slowness 2 1 true
