execute if entity @s[tag=wl.seen] run return 0
scoreboard players operation #net wl.v = @s wl.id
function wl:power/flood
