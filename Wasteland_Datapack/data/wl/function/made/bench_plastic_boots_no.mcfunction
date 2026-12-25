clear @s *[minecraft:custom_data~{wl:"plastic_boots"}] 1
function wl:made/bench_plastic_boots_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
