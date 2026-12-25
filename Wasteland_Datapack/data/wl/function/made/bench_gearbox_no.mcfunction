clear @s *[minecraft:custom_data~{wl:"gearbox"}] 1
function wl:made/bench_gearbox_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
