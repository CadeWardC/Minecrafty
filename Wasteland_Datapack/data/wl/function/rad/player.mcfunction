scoreboard players add @s wl.dose 0
scoreboard players set #in wl.v 0
execute if entity @e[type=minecraft:marker,tag=wl.rad,tag=!wl.leak,distance=..30] run scoreboard players set #in wl.v 1
execute if entity @e[type=minecraft:marker,tag=wl.leak,distance=..16] run scoreboard players set #in wl.v 1
execute if score #in wl.v matches 1 run playsound minecraft:block.note_block.hat player @s ~ ~ ~ .5 1.8
execute if score #in wl.v matches 0 if items entity @s container.* minecraft:music_disc_5[minecraft:custom_data~{wl:"uranium"}] run scoreboard players set #in wl.v 2
execute if score #in wl.v matches 0 if items entity @s weapon.offhand minecraft:music_disc_5[minecraft:custom_data~{wl:"uranium"}] run scoreboard players set #in wl.v 2
execute if score #in wl.v matches 0 unless score @s wl.dose matches 1.. run return 0
execute if score #in wl.v matches 1.. if items entity @s armor.head minecraft:music_disc_5[minecraft:custom_data~{wl:"hazard_helmet"}] if items entity @s armor.chest minecraft:music_disc_5[minecraft:custom_data~{wl:"hazard_chestplate"}] if items entity @s armor.legs minecraft:music_disc_5[minecraft:custom_data~{wl:"hazard_leggings"}] if items entity @s armor.feet minecraft:music_disc_5[minecraft:custom_data~{wl:"hazard_boots"}] run return run function wl:rad/suited
execute if score #in wl.v matches 0 run return run scoreboard players remove @s wl.dose 1
execute if score @s wl.dose matches ..39 run scoreboard players add @s wl.dose 1
playsound minecraft:block.note_block.hat player @s ~ ~ ~ .6 2
execute if score #in wl.v matches 1 run title @s actionbar {"text": "Radiation! Get out, or wear a full Hazard Suit", "color": "green"}
execute if score #in wl.v matches 2 run title @s actionbar {"text": "The uranium burns you. Put it away, or wear a full Hazard Suit", "color": "green"}
execute if score #rad wl.v matches 1.. run return 0
execute if score @s wl.dose matches 21.. run return run damage @s 2 wl:radiation
execute if score @s wl.dose matches 6.. run damage @s 1 wl:radiation
