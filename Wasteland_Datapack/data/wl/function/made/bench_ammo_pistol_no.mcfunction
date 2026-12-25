clear @s *[minecraft:custom_data~{wl:"ammo_pistol"}] 24
function wl:made/bench_ammo_pistol_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
