clear @s *[minecraft:custom_data~{wl:"scrap"}] 2
function wl:made/bench_scrap_0_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
