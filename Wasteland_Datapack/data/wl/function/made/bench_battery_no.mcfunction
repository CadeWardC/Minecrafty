clear @s *[minecraft:custom_data~{wl:"battery"}] 1
function wl:made/bench_battery_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
