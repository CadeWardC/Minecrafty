clear @s *[minecraft:custom_data~{wl:"long_barrel"}] 1
function wl:made/bench_long_barrel_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
