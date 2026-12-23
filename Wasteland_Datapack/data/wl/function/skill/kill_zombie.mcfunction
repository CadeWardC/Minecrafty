scoreboard players remove @s wl.k_zombie 1
function wl:skill/kill
execute if score @s wl.k_zombie matches 1.. run function wl:skill/kill_zombie
