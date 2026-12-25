clear @s *[minecraft:custom_data~{wl:"turbine"}] 1
function wl:made/bench_turbine_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
