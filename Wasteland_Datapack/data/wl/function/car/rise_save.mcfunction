scoreboard players operation #v wl.v = @s wl.vy
scoreboard players operation #r wl.v = @s wl.rate
scoreboard players set #by wl.v 28
scoreboard players set #j wl.v 4
scoreboard players set #k wl.v 8
function wl:car/ease
scoreboard players operation @s wl.vy = #v wl.v
scoreboard players operation @s wl.rate = #r wl.v
