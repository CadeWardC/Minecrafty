clear @s *[minecraft:custom_data~{wl:"ammo_shell"}] 8
function wl:made/bench_ammo_shell_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
