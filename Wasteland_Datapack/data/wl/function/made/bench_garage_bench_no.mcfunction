clear @s *[minecraft:custom_data~{wl:"garage_bench"}] 1
function wl:made/bench_garage_bench_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
