clear @s *[minecraft:custom_data~{wl:"scrap"}] 4
function wl:made/bench_scrap_1_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
