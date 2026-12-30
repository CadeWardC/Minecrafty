execute if score @s wl.mt matches 1.. run return 0
execute if entity @s[tag=wl.swing] run return run function wl:boss/hooked
execute if score @s wl.pw matches 1.. run return 0
execute if entity @s[tag=wl.roping] run return 0
execute if entity @s[tag=wl.b_butcher] run return run function wl:boss/next_butcher
execute if entity @s[tag=wl.b_brood] run return run function wl:boss/next_brood
execute if entity @s[tag=wl.b_jugger] run return run function wl:boss/next_jugger
execute if entity @s[tag=wl.b_storm] run return run function wl:boss/next_storm
execute if entity @s[tag=wl.b_overlord] run return run function wl:boss/next_overlord
