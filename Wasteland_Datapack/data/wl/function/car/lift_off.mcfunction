function wl:car/above
execute if score #h wl.v matches 7.. run return 0
scoreboard players operation #h wl.v *= #rise wl.v
scoreboard players add #h wl.v 10
scoreboard players operation #to wl.v < #h wl.v
