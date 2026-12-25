clear @s *[minecraft:custom_data~{wl:"hazard_leggings"}] 1
function wl:made/bench_hazard_leggings_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
