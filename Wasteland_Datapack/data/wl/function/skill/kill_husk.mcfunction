scoreboard players remove @s wl.k_husk 1
function wl:skill/kill
execute if score @s wl.k_husk matches 1.. run function wl:skill/kill_husk
