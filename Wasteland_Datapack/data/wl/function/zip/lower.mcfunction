execute store result score #q wl.v run data get entity @s Pos[1] 100
execute if score #q wl.v <= #y wl.v run tag @s add wl.cand
