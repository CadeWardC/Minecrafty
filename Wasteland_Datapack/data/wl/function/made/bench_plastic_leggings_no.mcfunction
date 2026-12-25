clear @s *[minecraft:custom_data~{wl:"plastic_leggings"}] 1
function wl:made/bench_plastic_leggings_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
