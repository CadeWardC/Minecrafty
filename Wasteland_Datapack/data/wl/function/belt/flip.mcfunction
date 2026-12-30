scoreboard players set #to wl.v 1
execute if score @s wl.mode matches 1 run scoreboard players set #to wl.v 0
function wl:belt/flip_up
execute positioned ~ ~-1 ~ as @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.1,limit=1] at @s run function wl:belt/flip_down
playsound minecraft:block.lever.click block @a ~ ~ ~ .6 1
execute if score #to wl.v matches 0 run title @a[tag=wl.who] actionbar {"text": "The elevator goes up", "color": "green"}
execute if score #to wl.v matches 1 run title @a[tag=wl.who] actionbar {"text": "The elevator goes down", "color": "green"}
