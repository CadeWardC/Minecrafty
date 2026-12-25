clear @s *[minecraft:custom_data~{wl:"rapid_trigger"}] 1
function wl:made/bench_rapid_trigger_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
