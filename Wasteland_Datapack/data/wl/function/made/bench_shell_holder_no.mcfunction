clear @s *[minecraft:custom_data~{wl:"shell_holder"}] 1
function wl:made/bench_shell_holder_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
