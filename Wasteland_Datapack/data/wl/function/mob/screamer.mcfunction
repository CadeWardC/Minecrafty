execute if entity @s[tag=wl.screaming] run return run function wl:mob/screaming
execute if score @s wl.pw matches 1.. run return 0
execute unless entity @a[tag=wl.prey,distance=..20] run return 0
tag @s add wl.screaming
scoreboard players set @s wl.pw 5
playsound wl:scream hostile @a ~ ~ ~ 3
effect give @s minecraft:slowness 3 6 true
