execute if score #diff wl.v matches 0 run return 0
scoreboard players set #near wl.v 0
execute as @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,predicate=wl:overworld] at @s run function wl:drop/close
execute if score #near wl.v matches 0 run return 0
execute store result storage wl:raid d.x int 1 run scoreboard players get #drop_x wl.v
execute store result storage wl:raid d.z int 1 run scoreboard players get #drop_z wl.v
function wl:drop/arrive with storage wl:raid d
