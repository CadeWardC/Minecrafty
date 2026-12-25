clear @s *[minecraft:custom_data~{wl:"scrap"}] 1
function wl:made/bench_scrap_2_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
