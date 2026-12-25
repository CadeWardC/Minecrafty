# ran dry: it stays off until there is something to work with. A fuse box still gives out what comes in
execute if score #box wl.v matches 1 run function wl:power/ration
execute if score #box wl.v matches 1 if score #real wl.v matches 1 run scoreboard players operation #store wl.v -= #used wl.v
execute if score #store wl.v matches 600.. run scoreboard players set #dry wl.v 0
function wl:power/share
