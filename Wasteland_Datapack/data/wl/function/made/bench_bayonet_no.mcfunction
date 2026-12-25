clear @s *[minecraft:custom_data~{wl:"bayonet"}] 1
function wl:made/bench_bayonet_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
