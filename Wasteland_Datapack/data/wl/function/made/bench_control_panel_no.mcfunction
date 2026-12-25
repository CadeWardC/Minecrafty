clear @s *[minecraft:custom_data~{wl:"control_panel"}] 1
function wl:made/bench_control_panel_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
