scoreboard players set @s wl.slow_aim 0
scoreboard players add @s wl.slow 1
execute if score @s wl.slow matches 2.. run scoreboard players set @s wl.slow 0
execute if score @s wl.slow matches 1 run title @s actionbar {"text": "Slow aim is on: 40% slower while you aim", "color": "green"}
execute if score @s wl.slow matches 0 run title @s actionbar {"text": "Slow aim is off", "color": "yellow"}
