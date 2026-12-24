scoreboard players operation #xp wl.v = #dealt wl.v
scoreboard players add #xp wl.v 5
scoreboard players set #w wl.v 10
scoreboard players operation #xp wl.v /= #w wl.v
execute if score #xp wl.v matches ..0 run scoreboard players set #xp wl.v 1
function wl:skill/gain_melee
