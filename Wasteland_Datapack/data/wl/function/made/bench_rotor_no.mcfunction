clear @s *[minecraft:custom_data~{wl:"rotor"}] 1
function wl:made/bench_rotor_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
