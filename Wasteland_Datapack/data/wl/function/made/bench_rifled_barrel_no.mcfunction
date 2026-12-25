clear @s *[minecraft:custom_data~{wl:"rifled_barrel"}] 1
function wl:made/bench_rifled_barrel_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
