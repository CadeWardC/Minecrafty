scoreboard players remove @s wl.k_drowned 1
function wl:skill/kill
execute if score @s wl.k_drowned matches 1.. run function wl:skill/kill_drowned
