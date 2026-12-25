clear @s *[minecraft:custom_data~{wl:"hazard_chestplate"}] 1
function wl:made/bench_hazard_chestplate_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
