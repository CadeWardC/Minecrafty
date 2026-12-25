clear @s *[minecraft:custom_data~{wl:"lucky_charm"}] 1
function wl:made/bench_lucky_charm_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
