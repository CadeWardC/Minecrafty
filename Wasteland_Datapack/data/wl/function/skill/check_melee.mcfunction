function wl:skill/need_melee
execute if score @s wl.melee_xp < #need wl.v run return 0
scoreboard players operation @s wl.melee_xp -= #need wl.v
scoreboard players add @s wl.melee 1
execute if score @s wl.melee matches 50.. run scoreboard players set @s wl.melee_xp 0
tellraw @s [{"text": "Melee", "color": "yellow"},{"text": " is now level ", "color": "gray"},{"score":{"name":"@s","objective":"wl.melee"},"color":"white"},{"text": "  ", "color": "white"},{"text": "[Skills]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger wl.skills"}, "hover_event": {"action": "show_text", "value": "See what your skills do"}}]
execute at @s run playsound minecraft:entity.player.levelup player @s ~ ~ ~ .5 1.6
execute if score @s wl.melee matches ..49 run function wl:skill/check_melee
