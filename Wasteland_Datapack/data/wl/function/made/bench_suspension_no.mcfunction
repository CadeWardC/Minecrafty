# thrown out of the table at once? Then it stays made, and nothing comes back
execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"suspension"}] 1
execute if score #n wl.v matches 1.. run function wl:made/bench_suspension_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
