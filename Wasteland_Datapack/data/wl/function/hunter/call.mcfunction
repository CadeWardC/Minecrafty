execute if score #hunter wl.v matches 1.. run return run title @s actionbar {"text": "It is already out there", "color": "yellow"}
tag @a remove wl.hprey
tag @s add wl.hprey
execute store result storage wl:raid h.yaw int 1 run random value 0..359
function wl:hunter/spot with storage wl:raid h
