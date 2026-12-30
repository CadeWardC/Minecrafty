# a zombie that drowns would turn into something else
data merge entity @s {Motion:[0d,0d,0d],InWaterTime:0}
execute if score #deep wl.v matches 0 run return run function wl:mob/wading
execute if entity @s[tag=wl.runner] run return run function wl:mob/swim_fast
execute if entity @s[tag=wl.tank] run return run function wl:mob/swim_slow
execute if entity @s[tag=wl.riot] run return run function wl:mob/swim_slow
function wl:mob/swim_speed
