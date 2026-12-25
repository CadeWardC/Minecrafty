clear @s *[minecraft:custom_data~{wl:"mine"}] 2
function wl:made/bench_mine_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
