execute if entity @s[tag=wl.on] run return run function wl:reactor/burst
execute if score @s wl.tank matches 3600.. run function wl:reactor/rods
