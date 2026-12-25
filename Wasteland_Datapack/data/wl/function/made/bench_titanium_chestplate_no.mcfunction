clear @s *[minecraft:custom_data~{wl:"titanium_chestplate"}] 1
function wl:made/bench_titanium_chestplate_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
