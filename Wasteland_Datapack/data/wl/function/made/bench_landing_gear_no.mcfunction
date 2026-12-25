clear @s *[minecraft:custom_data~{wl:"landing_gear"}] 1
function wl:made/bench_landing_gear_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
