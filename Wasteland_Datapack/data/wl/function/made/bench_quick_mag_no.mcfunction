clear @s *[minecraft:custom_data~{wl:"quick_mag"}] 1
function wl:made/bench_quick_mag_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
