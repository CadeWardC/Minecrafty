execute if score @s wl.rf matches 5.. run scoreboard players set @s wl.rf 5
scoreboard players remove @s wl.rf 1
execute if score @s wl.rf matches 0 run return run function wl:gun/down
function wl:gun/frame_show
