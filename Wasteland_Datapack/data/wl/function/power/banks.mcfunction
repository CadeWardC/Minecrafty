execute if score #real wl.v matches 1 run scoreboard players operation #store wl.v += #make wl.v
execute if score #dry wl.v matches 1 if score #live wl.v matches 0 run return run function wl:power/wait
execute if score #real wl.v matches 1 run scoreboard players operation #store wl.v -= #use wl.v
scoreboard players set #dry wl.v 0
execute if score #store wl.v matches ..0 if score #live wl.v matches 0 run scoreboard players set #dry wl.v 1
scoreboard players set #live wl.v 1
execute if score #dry wl.v matches 1 run scoreboard players set #live wl.v 0
function wl:power/share
