clear @s *[minecraft:custom_data~{wl:"ext_mag"}] 1
function wl:made/bench_ext_mag_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
