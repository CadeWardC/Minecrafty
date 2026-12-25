clear @s *[minecraft:custom_data~{wl:"copper_wire"}] 8
function wl:made/bench_copper_wire_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
