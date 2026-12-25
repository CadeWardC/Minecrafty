clear @s *[minecraft:custom_data~{wl:"scrap_leggings"}] 1
function wl:made/bench_scrap_leggings_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
