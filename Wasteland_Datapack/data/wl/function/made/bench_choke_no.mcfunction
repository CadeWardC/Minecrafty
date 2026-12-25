clear @s *[minecraft:custom_data~{wl:"choke"}] 1
function wl:made/bench_choke_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
