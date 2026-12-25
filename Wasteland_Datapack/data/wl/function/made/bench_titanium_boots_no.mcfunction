clear @s *[minecraft:custom_data~{wl:"titanium_boots"}] 1
function wl:made/bench_titanium_boots_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
