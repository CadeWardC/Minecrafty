clear @s *[minecraft:custom_data~{wl:"foregrip"}] 1
function wl:made/bench_foregrip_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
