function wl:skill/need_medic
execute if score @s wl.medic_xp < #need wl.v run return 0
scoreboard players operation @s wl.medic_xp -= #need wl.v
scoreboard players add @s wl.medic 1
execute if score @s wl.medic matches 50.. run scoreboard players set @s wl.medic_xp 0
tellraw @s [{"text": "Medic", "color": "dark_green"},{"text": " is now level ", "color": "gray"},{"score":{"name":"@s","objective":"wl.medic"},"color":"white"},{"text": "  ", "color": "white"},{"text": "[Skills]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger wl.skills"}, "hover_event": {"action": "show_text", "value": "See what your skills do"}}]
execute at @s run playsound minecraft:entity.player.levelup player @s ~ ~ ~ .5 1.6
execute if score @s wl.medic matches ..49 run function wl:skill/check_medic
