clear @s *[minecraft:custom_data~{wl:"red_dot"}] 1
function wl:made/bench_red_dot_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
