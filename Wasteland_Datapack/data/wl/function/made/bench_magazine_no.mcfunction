clear @s *[minecraft:custom_data~{wl:"magazine"}] 1
function wl:made/bench_magazine_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
