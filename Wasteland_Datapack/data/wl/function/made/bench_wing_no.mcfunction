clear @s *[minecraft:custom_data~{wl:"wing"}] 1
function wl:made/bench_wing_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
