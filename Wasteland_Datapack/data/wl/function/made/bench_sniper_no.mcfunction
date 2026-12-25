clear @s *[minecraft:custom_data~{wl:"sniper"}] 1
function wl:made/bench_sniper_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
