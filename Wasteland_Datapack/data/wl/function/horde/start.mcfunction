# run as a player: a pack gathers 40 blocks away and comes for them
execute store result score #n wl.v run random value 10..18
playsound wl:horde hostile @a[distance=..80] ~ ~ ~ 1
tellraw @a[distance=..80] {"text": "You hear a horde coming.", "color": "dark_red"}
scoreboard players set #far wl.v 40
function wl:horde/gather
