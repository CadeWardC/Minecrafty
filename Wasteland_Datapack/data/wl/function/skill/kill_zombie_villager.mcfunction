scoreboard players remove @s wl.k_zombie_villager 1
function wl:skill/kill
execute if score @s wl.k_zombie_villager matches 1.. run function wl:skill/kill_zombie_villager
