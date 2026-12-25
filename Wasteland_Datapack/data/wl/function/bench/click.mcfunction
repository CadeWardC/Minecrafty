scoreboard players operation #use wl.v = @s wl.use
scoreboard players set @s wl.use 0
tag @s add wl.click
function wl:bench/clicked
tag @s remove wl.click
