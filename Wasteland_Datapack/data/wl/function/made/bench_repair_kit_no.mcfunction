clear @s *[minecraft:custom_data~{wl:"repair_kit"}] 1
function wl:made/bench_repair_kit_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
