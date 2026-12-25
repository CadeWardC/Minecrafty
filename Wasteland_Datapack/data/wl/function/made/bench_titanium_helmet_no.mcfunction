clear @s *[minecraft:custom_data~{wl:"titanium_helmet"}] 1
function wl:made/bench_titanium_helmet_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
