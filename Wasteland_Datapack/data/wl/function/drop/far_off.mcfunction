execute if score #drop wl.v matches 1..3 run return run title @s actionbar {"text": "There already is a supply drop", "color": "yellow"}
execute if score #drop wl.v matches 4 run function wl:drop/clear
execute store result score #drop_x wl.v run data get entity @s Pos[0]
execute store result score #drop_z wl.v run data get entity @s Pos[2]
execute store result score #a wl.v run random value 90..145
execute store result score #b wl.v run random value -65..65
execute store result score #r wl.v run random value 0..3
execute if score #r wl.v matches 1 run scoreboard players operation #a wl.v *= #-1 wl.v
execute if score #r wl.v matches 3 run scoreboard players operation #a wl.v *= #-1 wl.v
execute if score #r wl.v matches ..1 run scoreboard players operation #a wl.v >< #b wl.v
scoreboard players operation #drop_x wl.v += #a wl.v
scoreboard players operation #drop_z wl.v += #b wl.v
scoreboard players set #drop wl.v 1
scoreboard players set #drop_left wl.v 1200
execute as @a[predicate=wl:overworld] at @s run function wl:drop/tell
