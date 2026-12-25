clear @s *[minecraft:custom_data~{wl:"receiver"}] 1
function wl:made/bench_receiver_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
