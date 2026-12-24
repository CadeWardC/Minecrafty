scoreboard players operation #d wl.v = #to wl.v
scoreboard players operation #d wl.v -= #v wl.v
scoreboard players operation #w wl.v = #d wl.v
scoreboard players operation #w wl.v /= #k wl.v
execute if score #d wl.v matches 1.. if score #w wl.v matches ..0 run scoreboard players set #w wl.v 1
scoreboard players operation #w wl.v < #by wl.v
scoreboard players operation #by wl.v *= #-1 wl.v
scoreboard players operation #w wl.v > #by wl.v
scoreboard players operation #w wl.v -= #r wl.v
scoreboard players operation #w wl.v < #j wl.v
scoreboard players operation #j wl.v *= #-1 wl.v
scoreboard players operation #w wl.v > #j wl.v
scoreboard players operation #r wl.v += #w wl.v
execute if score #d wl.v matches 0.. run scoreboard players operation #r wl.v < #d wl.v
execute if score #d wl.v matches ..0 run scoreboard players operation #r wl.v > #d wl.v
scoreboard players operation #v wl.v += #r wl.v
