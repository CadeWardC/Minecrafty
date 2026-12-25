clear @s *[minecraft:custom_data~{wl:"plastic_chestplate"}] 1
function wl:made/bench_plastic_chestplate_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
