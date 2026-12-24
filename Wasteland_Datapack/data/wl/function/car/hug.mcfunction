function wl:car/above
scoreboard players add #h wl.v 1
scoreboard players operation #h wl.v *= #hug wl.v
scoreboard players operation #h wl.v *= #-1 wl.v
scoreboard players operation #to wl.v > #h wl.v
