clear @s *[minecraft:custom_data~{wl:"bolt"}] 1
function wl:made/bench_bolt_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
