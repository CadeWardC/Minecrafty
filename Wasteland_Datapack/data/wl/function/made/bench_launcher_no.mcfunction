clear @s *[minecraft:custom_data~{wl:"launcher"}] 1
function wl:made/bench_launcher_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
