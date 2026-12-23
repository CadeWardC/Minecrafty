scoreboard players operation #xp wl.v = #gx wl.v
scoreboard players operation #xp wl.v /= #100 wl.v
execute if score #xp wl.v matches 0 run scoreboard players set #xp wl.v 1
function wl:skill/gain_gunplay
