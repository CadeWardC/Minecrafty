scoreboard players set #near wl.v 0
execute as @a[distance=..9] if items entity @s weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"cable"}] run scoreboard players set #near wl.v 1
execute positioned ~ ~.5 ~ unless entity @e[type=minecraft:item_display,tag=wl.d_turret,distance=..0.4] run scoreboard players set #near wl.v 0
execute if score #near wl.v matches 0 run kill @s
