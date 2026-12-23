function wl:skill/need_driving
execute if score @s wl.driving_xp < #need wl.v run return 0
scoreboard players operation @s wl.driving_xp -= #need wl.v
scoreboard players add @s wl.driving 1
execute if score @s wl.driving matches 50.. run scoreboard players set @s wl.driving_xp 0
tellraw @s [{"text": "Driving", "color": "aqua"},{"text": " is now level ", "color": "gray"},{"score":{"name":"@s","objective":"wl.driving"},"color":"white"},{"text": "  ", "color": "white"},{"text": "[Skills]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger wl.skills"}, "hover_event": {"action": "show_text", "value": "See what your skills do"}}]
execute at @s run playsound minecraft:entity.player.levelup player @s ~ ~ ~ .5 1.6
execute if score @s wl.driving matches ..49 run function wl:skill/check_driving
