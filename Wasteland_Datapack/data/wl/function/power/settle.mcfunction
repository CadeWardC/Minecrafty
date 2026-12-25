execute if score @s wl.hold matches 1.. if entity @s[tag=!wl.on] run return run function wl:power/sensed
execute if score @s wl.hold matches 0 if entity @s[tag=wl.on] run function wl:power/calm
