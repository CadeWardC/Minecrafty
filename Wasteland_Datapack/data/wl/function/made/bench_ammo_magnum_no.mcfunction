clear @s *[minecraft:custom_data~{wl:"ammo_magnum"}] 12
function wl:made/bench_ammo_magnum_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
