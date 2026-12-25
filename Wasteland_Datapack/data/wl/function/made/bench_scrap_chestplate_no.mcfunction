clear @s *[minecraft:custom_data~{wl:"scrap_chestplate"}] 1
function wl:made/bench_scrap_chestplate_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
