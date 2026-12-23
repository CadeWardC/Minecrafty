tag @s add wl.hunted
execute store result storage wl:mob h.yaw int 1 run random value 0..359
execute store result storage wl:mob h.far int 1 run scoreboard players get #far wl.v
function wl:horde/spot with storage wl:mob h
tag @s remove wl.hunted
