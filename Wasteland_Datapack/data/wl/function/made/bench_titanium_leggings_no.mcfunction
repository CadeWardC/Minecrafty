clear @s *[minecraft:custom_data~{wl:"titanium_leggings"}] 1
function wl:made/bench_titanium_leggings_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
