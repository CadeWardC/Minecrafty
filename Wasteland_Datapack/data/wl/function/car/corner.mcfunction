function wl:car/look
execute if score #to wl.v matches -300..300 run return 0
scoreboard players operation #a wl.v = #max wl.v
scoreboard players operation #a wl.v *= #55 wl.v
scoreboard players operation #a wl.v /= #100 wl.v
execute if score #a wl.v matches ..450 run scoreboard players set #a wl.v 450
scoreboard players operation #max wl.v < #a wl.v
