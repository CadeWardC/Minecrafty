execute store result score #transformer wl.v run clear @a[tag=wl.who,limit=1] minecraft:music_disc_5[minecraft:custom_data~{wl:"transformer"}] 0
execute store result score #motor wl.v run clear @a[tag=wl.who,limit=1] minecraft:music_disc_5[minecraft:custom_data~{wl:"motor"}] 0
execute store result score #copper_wire wl.v run clear @a[tag=wl.who,limit=1] minecraft:music_disc_5[minecraft:custom_data~{wl:"copper_wire"}] 0
scoreboard players set #ok wl.v 0
execute if score #transformer wl.v matches 2.. if score #motor wl.v matches 1.. if score #copper_wire wl.v matches 16.. run scoreboard players set #ok wl.v 1
execute if entity @a[tag=wl.who,gamemode=creative] run scoreboard players set #ok wl.v 1
execute if score #ok wl.v matches 0 run return run title @a[tag=wl.who] actionbar {"text": "Broken. Bring 2 Transformer, 1 Electric Motor, 16 Copper Wire", "color": "yellow"}
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"transformer"}] 2
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"motor"}] 1
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_5[minecraft:custom_data~{wl:"copper_wire"}] 16
function wl:power/on
playsound minecraft:block.beacon.activate block @a ~ ~ ~ 3 .7
tellraw @a[distance=..100] {"text": "The power is back on in this city! Street lights and gas pumps work again.", "color": "gold"}
scoreboard players set #xp wl.v 50
execute as @a[tag=wl.who,limit=1] at @s run function wl:skill/gain_building
function wl:power/solve_now
