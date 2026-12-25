clear @s *[minecraft:custom_data~{wl:"barricade_wood"}] 2
function wl:made/bench_barricade_wood_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
