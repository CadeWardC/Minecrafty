clear @s *[minecraft:custom_data~{wl:"motor"}] 1
function wl:made/bench_motor_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
