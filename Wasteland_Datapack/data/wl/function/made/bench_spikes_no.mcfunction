clear @s *[minecraft:custom_data~{wl:"spikes"}] 2
function wl:made/bench_spikes_back
tellraw @s {"text": "You need a Workbench for that", "color": "red"}
