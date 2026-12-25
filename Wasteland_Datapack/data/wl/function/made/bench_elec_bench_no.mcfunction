clear @s *[minecraft:custom_data~{wl:"elec_bench"}] 1
function wl:made/bench_elec_bench_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
