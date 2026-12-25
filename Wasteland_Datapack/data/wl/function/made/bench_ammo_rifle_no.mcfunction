clear @s *[minecraft:custom_data~{wl:"ammo_rifle"}] 20
function wl:made/bench_ammo_rifle_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
