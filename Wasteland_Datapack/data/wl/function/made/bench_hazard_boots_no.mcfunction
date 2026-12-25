clear @s *[minecraft:custom_data~{wl:"hazard_boots"}] 1
function wl:made/bench_hazard_boots_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
