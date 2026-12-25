clear @s *[minecraft:custom_data~{wl:"engine"}] 1
function wl:made/bench_engine_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
