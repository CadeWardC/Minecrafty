clear @s *[minecraft:custom_data~{wl:"stock"}] 1
function wl:made/bench_stock_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
