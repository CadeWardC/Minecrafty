clear @s *[minecraft:custom_data~{wl:"flashlight"}] 1
function wl:made/bench_flashlight_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
