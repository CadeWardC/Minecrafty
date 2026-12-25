clear @s *[minecraft:custom_data~{wl:"air_bench"}] 1
function wl:made/bench_air_bench_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
