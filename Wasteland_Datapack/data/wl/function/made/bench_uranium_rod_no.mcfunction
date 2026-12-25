clear @s *[minecraft:custom_data~{wl:"uranium_rod"}] 1
function wl:made/bench_uranium_rod_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
