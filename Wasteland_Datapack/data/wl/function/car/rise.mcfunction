execute if score #falls wl.v matches 1 run return run function wl:car/rise_fall
execute if score @s wl.vy matches ..-1 if score #to wl.v > @s wl.vy run return run function wl:car/rise_save
# slower than now: it stops a little quicker than it got going
scoreboard players operation #n wl.v = #to wl.v
execute if score #n wl.v matches ..-1 run scoreboard players operation #n wl.v *= #-1 wl.v
scoreboard players operation #m wl.v = @s wl.vy
execute if score #m wl.v matches ..-1 run scoreboard players operation #m wl.v *= #-1 wl.v
execute if score #n wl.v < #m wl.v run return run function wl:car/rise_stop
scoreboard players operation #v wl.v = @s wl.vy
scoreboard players operation #r wl.v = @s wl.rate
scoreboard players operation #by wl.v = #lift wl.v
scoreboard players set #j wl.v 1
scoreboard players set #k wl.v 12
function wl:car/ease
scoreboard players operation @s wl.vy = #v wl.v
scoreboard players operation @s wl.rate = #r wl.v
