execute if score #store wl.v matches ..-1 run scoreboard players set #store wl.v 0
scoreboard players operation #each wl.v = #store wl.v
scoreboard players operation #each wl.v /= #banks wl.v
scoreboard players operation #rest wl.v = #store wl.v
scoreboard players operation #rest wl.v %= #banks wl.v
execute if score #each wl.v matches 12000.. run scoreboard players set #rest wl.v 0
execute if score #each wl.v matches 12000.. run scoreboard players set #each wl.v 12000
