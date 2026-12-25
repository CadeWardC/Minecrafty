clear @s *[minecraft:custom_data~{wl:"trigger"}] 1
function wl:made/bench_trigger_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
