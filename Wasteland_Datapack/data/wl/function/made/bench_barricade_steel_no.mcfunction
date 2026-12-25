clear @s *[minecraft:custom_data~{wl:"barricade_steel"}] 2
function wl:made/bench_barricade_steel_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
