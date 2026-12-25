clear @s *[minecraft:custom_data~{wl:"bipod"}] 1
function wl:made/bench_bipod_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
