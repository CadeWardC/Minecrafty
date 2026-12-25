clear @s *[minecraft:custom_data~{wl:"plastic_helmet"}] 1
function wl:made/bench_plastic_helmet_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
