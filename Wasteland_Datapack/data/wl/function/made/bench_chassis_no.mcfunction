clear @s *[minecraft:custom_data~{wl:"chassis"}] 1
function wl:made/bench_chassis_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
