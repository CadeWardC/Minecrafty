clear @s *[minecraft:custom_data~{wl:"wire"}] 3
function wl:made/bench_wire_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
