clear @s *[minecraft:custom_data~{wl:"laser"}] 1
function wl:made/bench_laser_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
