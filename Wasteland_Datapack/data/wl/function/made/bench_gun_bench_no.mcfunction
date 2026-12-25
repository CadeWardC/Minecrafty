clear @s *[minecraft:custom_data~{wl:"gun_bench"}] 1
function wl:made/bench_gun_bench_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
