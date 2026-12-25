clear @s *[minecraft:custom_data~{wl:"hazard_helmet"}] 1
function wl:made/bench_hazard_helmet_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
