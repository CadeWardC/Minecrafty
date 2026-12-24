function wl:car/above
scoreboard players operation #h wl.v *= #flare wl.v
scoreboard players add #h wl.v 40
scoreboard players operation #to wl.v < #h wl.v
