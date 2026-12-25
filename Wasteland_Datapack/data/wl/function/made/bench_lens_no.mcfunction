clear @s *[minecraft:custom_data~{wl:"lens"}] 1
function wl:made/bench_lens_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
