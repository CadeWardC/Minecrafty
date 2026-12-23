function wl:skill/need_gunplay
execute if score @s wl.gunplay_xp < #need wl.v run return 0
scoreboard players operation @s wl.gunplay_xp -= #need wl.v
scoreboard players add @s wl.gunplay 1
execute if score @s wl.gunplay matches 50.. run scoreboard players set @s wl.gunplay_xp 0
tellraw @s [{"text": "Gunplay", "color": "red"},{"text": " is now level ", "color": "gray"},{"score":{"name":"@s","objective":"wl.gunplay"},"color":"white"},{"text": "  ", "color": "white"},{"text": "[Skills]", "color": "yellow", "click_event": {"action": "run_command", "command": "trigger wl.skills"}, "hover_event": {"action": "show_text", "value": "See what your skills do"}}]
execute at @s run playsound minecraft:entity.player.levelup player @s ~ ~ ~ .5 1.6
execute if score @s wl.gunplay matches ..49 run function wl:skill/check_gunplay
