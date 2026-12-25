clear @s *[minecraft:custom_data~{wl:"propeller"}] 1
function wl:made/bench_propeller_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
