clear @s *[minecraft:custom_data~{wl:"transformer"}] 1
function wl:made/bench_transformer_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
