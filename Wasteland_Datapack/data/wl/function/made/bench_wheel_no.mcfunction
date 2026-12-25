clear @s *[minecraft:custom_data~{wl:"wheel"}] 1
function wl:made/bench_wheel_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
