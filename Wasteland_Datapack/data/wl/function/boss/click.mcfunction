scoreboard players operation #use wl.v = @s wl.use
scoreboard players set @s wl.use 0
execute unless entity @e[type=minecraft:item_display,tag=wl.d_altar,distance=..7,limit=1,sort=nearest] run return 0
execute store result score #diff wl.v run difficulty
execute if score #diff wl.v matches 0 run return run title @s actionbar {"text": "Nothing answers on Peaceful", "color": "yellow"}
execute at @e[type=minecraft:item_display,tag=wl.d_altar,distance=..7,limit=1,sort=nearest] if entity @e[type=minecraft:zombie,tag=wl.boss,tag=wl.called,distance=..100] run return run title @s actionbar {"text": "One at a time", "color": "yellow"}
execute at @e[type=minecraft:item_display,tag=wl.d_altar,distance=..7,limit=1,sort=nearest] if entity @e[type=minecraft:marker,tag=wl.rite,distance=..100] run return run title @s actionbar {"text": "One at a time", "color": "yellow"}
execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"soul"}] 0
execute if score #use wl.v matches 900 if score #n wl.v matches ..2 if entity @s[gamemode=!creative] run return run title @s actionbar {"text": "You need 3 Human Souls", "color": "red"}
execute if score #use wl.v matches 900 at @e[type=minecraft:item_display,tag=wl.d_altar,distance=..7,limit=1,sort=nearest] run function wl:boss/rite_butcher
execute if score #use wl.v matches 901 if score #n wl.v matches ..5 if entity @s[gamemode=!creative] run return run title @s actionbar {"text": "You need 6 Human Souls", "color": "red"}
execute if score #use wl.v matches 901 at @e[type=minecraft:item_display,tag=wl.d_altar,distance=..7,limit=1,sort=nearest] run function wl:boss/rite_brood
execute if score #use wl.v matches 902 if score #n wl.v matches ..9 if entity @s[gamemode=!creative] run return run title @s actionbar {"text": "You need 10 Human Souls", "color": "red"}
execute if score #use wl.v matches 902 at @e[type=minecraft:item_display,tag=wl.d_altar,distance=..7,limit=1,sort=nearest] run function wl:boss/rite_jugger
execute if score #use wl.v matches 903 if score #n wl.v matches ..14 if entity @s[gamemode=!creative] run return run title @s actionbar {"text": "You need 15 Human Souls", "color": "red"}
execute if score #use wl.v matches 903 at @e[type=minecraft:item_display,tag=wl.d_altar,distance=..7,limit=1,sort=nearest] run function wl:boss/rite_storm
execute if score #use wl.v matches 904 if score #n wl.v matches ..24 if entity @s[gamemode=!creative] run return run title @s actionbar {"text": "You need 25 Human Souls", "color": "red"}
execute if score #use wl.v matches 904 at @e[type=minecraft:item_display,tag=wl.d_altar,distance=..7,limit=1,sort=nearest] run function wl:boss/rite_overlord
