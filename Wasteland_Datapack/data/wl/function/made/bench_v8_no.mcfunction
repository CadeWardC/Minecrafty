clear @s *[minecraft:custom_data~{wl:"v8"}] 1
function wl:made/bench_v8_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
