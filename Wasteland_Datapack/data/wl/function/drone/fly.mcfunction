execute if score #f wl.v matches 1 if score @s wl.gs matches ..8 run scoreboard players add @s wl.gs 1
execute if score #f wl.v matches -1 if score @s wl.gs matches -4.. run scoreboard players remove @s wl.gs 1
execute if score #f wl.v matches 0 if score @s wl.gs matches 1.. run scoreboard players remove @s wl.gs 1
execute if score #f wl.v matches 0 if score @s wl.gs matches ..-1 run scoreboard players add @s wl.gs 1

scoreboard players operation #s wl.v = @s wl.gs
scoreboard players set #bump wl.v 0
scoreboard players set #far wl.v 0
execute as @e[type=minecraft:item_display,tag=wl.my,limit=1] at @s run function wl:drone/move
execute if score #bump wl.v matches 1 run scoreboard players set @s wl.gs 0
execute if score @s wl.gw matches 1.. run scoreboard players remove @s wl.gw 1
execute if score #up wl.v matches 1 if score #dn wl.v matches 1 if score @s wl.gw matches 0 run function wl:drone/drop
execute if score #r wl.v matches 0 at @e[type=minecraft:item_display,tag=wl.my,limit=1] run playsound minecraft:entity.parrot.fly player @a ~ ~ ~ .6 1.9
execute if score #r wl.v matches 7 at @e[type=minecraft:item_display,tag=wl.my,limit=1] run playsound minecraft:entity.parrot.fly player @a ~ ~ ~ .6 1.9
execute if score #r wl.v matches 14 at @e[type=minecraft:item_display,tag=wl.my,limit=1] run playsound minecraft:entity.parrot.fly player @a ~ ~ ~ .6 1.9
execute if score #far wl.v matches 1 run return run title @s actionbar {"text": "The signal ends here", "color": "red"}
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"grenade"}] 0
execute if score #r wl.v matches 3 run title @s actionbar ["",{"text": "Battery ", "color": "gray"},{score:{name:"@s",objective:"wl.bat"},color:"green"},{"text": " s   ", "color": "gray"},{"text": "W S A D", "color": "yellow"},{"text": " fly   ", "color": "gray"},{"text": "Space", "color": "yellow"},{"text": " up   ", "color": "gray"},{"text": "Ctrl", "color": "yellow"},{"text": " down   ", "color": "gray"},{"text": "both", "color": "yellow"},{"text": " grenade (", "color": "gray"},{score:{name:"#n",objective:"wl.v"},color:"white"},{"text": ")   ", "color": "gray"},{"text": "Sneak", "color": "yellow"},{"text": " stop", "color": "gray"}]
execute if score #r wl.v matches 13 run title @s actionbar ["",{"text": "Battery ", "color": "gray"},{score:{name:"@s",objective:"wl.bat"},color:"green"},{"text": " s   ", "color": "gray"},{"text": "W S A D", "color": "yellow"},{"text": " fly   ", "color": "gray"},{"text": "Space", "color": "yellow"},{"text": " up   ", "color": "gray"},{"text": "Ctrl", "color": "yellow"},{"text": " down   ", "color": "gray"},{"text": "both", "color": "yellow"},{"text": " grenade (", "color": "gray"},{score:{name:"#n",objective:"wl.v"},color:"white"},{"text": ")   ", "color": "gray"},{"text": "Sneak", "color": "yellow"},{"text": " stop", "color": "gray"}]
