function wl:skill/need_building
execute if score @s wl.building_xp < #need wl.v run return 0
scoreboard players operation @s wl.building_xp -= #need wl.v
scoreboard players add @s wl.building 1
execute if score @s wl.building matches 50.. run scoreboard players set @s wl.building_xp 0
tellraw @s [{"text": "Building", "color": "blue"},{"text": " is now level ", "color": "gray"},{"score":{"name":"@s","objective":"wl.building"},"color":"white"},{"text": "  ", "color": "white"},{"text": "[Skills]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger wl.skills"}, "hover_event": {"action": "show_text", "value": "See what your skills do"}}]
execute at @s run playsound minecraft:entity.player.levelup player @s ~ ~ ~ .5 1.6
execute if score @s wl.building matches ..49 run function wl:skill/check_building
