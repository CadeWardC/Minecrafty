scoreboard players operation #v wl.v = @s wl.vy
scoreboard players operation #r wl.v = @s wl.rate
scoreboard players set #by wl.v 25
scoreboard players set #j wl.v 2
scoreboard players set #k wl.v 12
function wl:car/ease
scoreboard players operation @s wl.vy = #v wl.v
scoreboard players operation @s wl.rate = #r wl.v
