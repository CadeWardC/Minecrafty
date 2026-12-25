clear @s *[minecraft:custom_data~{wl:"attach_bench"}] 1
function wl:made/bench_attach_bench_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
