clear @s *[minecraft:custom_data~{wl:"turret"}] 1
function wl:made/bench_turret_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
