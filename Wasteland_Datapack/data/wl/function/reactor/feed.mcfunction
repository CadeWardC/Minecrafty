execute if score @s wl.tank matches 10801.. run scoreboard players set #fed wl.v 1
execute if score @s wl.tank matches 10801.. run return run title @a[tag=wl.who] actionbar {"text": "It holds 4 Fuel Rods, no more", "color": "yellow"}
scoreboard players add @s wl.tank 3600
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"uranium_rod"}] 1
playsound minecraft:block.copper.place block @a ~ ~ ~ 1 0.6
