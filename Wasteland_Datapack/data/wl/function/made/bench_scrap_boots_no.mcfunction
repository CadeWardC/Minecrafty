clear @s *[minecraft:custom_data~{wl:"scrap_boots"}] 1
function wl:made/bench_scrap_boots_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
