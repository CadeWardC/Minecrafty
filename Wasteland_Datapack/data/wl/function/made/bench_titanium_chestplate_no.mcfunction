# thrown out of the table at once? Then it stays made, and nothing comes back
scoreboard players set #n wl.v 0
execute if items entity @s player.cursor *[minecraft:custom_data~{wl:"titanium_chestplate"}] run scoreboard players set #n wl.v 1
execute if score #n wl.v matches 1 run item replace entity @s player.cursor with minecraft:air
execute if score #n wl.v matches 0 store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"titanium_chestplate"},minecraft:damage=0,minecraft:enchantments={}] 1
execute if score #n wl.v matches 1.. run function wl:made/bench_titanium_chestplate_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
