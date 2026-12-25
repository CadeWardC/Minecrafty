clear @s *[minecraft:custom_data~{wl:"circuit"}] 1
function wl:made/bench_circuit_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
