execute if score #light wl.v matches 0 run return 0
scoreboard players operation #t wl.v = #used wl.v
scoreboard players operation #t wl.v += #light wl.v
execute if score #t wl.v > #make wl.v run return 0
scoreboard players set #fed_light wl.v 1
scoreboard players operation #used wl.v = #t wl.v
