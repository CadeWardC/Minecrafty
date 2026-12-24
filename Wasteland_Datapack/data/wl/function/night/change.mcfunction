execute store result score #diff wl.v run difficulty
execute if score #said wl.v matches 0..2 if score #part wl.v matches 1 run function wl:night/dusk
execute if score #said wl.v matches 0..2 if score #part wl.v matches 2 run function wl:night/fall
execute if score #said wl.v matches 2 if score #part wl.v matches 0 run function wl:night/over
scoreboard players operation #said wl.v = #part wl.v
