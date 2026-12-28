scoreboard players operation #id wl.v = @s wl.id
execute as @e[type=minecraft:item_display,tag=wl.jack,distance=..6] if score @s wl.id = #id wl.v run tag @s add wl.going
execute if score @s wl.tank matches ..4799 run scoreboard players add @s wl.busy 1
execute if score @s wl.busy matches 120.. run scoreboard players add @s wl.tank 600
execute if score @s wl.busy matches 120.. run scoreboard players set @s wl.busy 0
execute if score #rock wl.v matches ..1 run playsound minecraft:block.piston.extend block @a ~ ~ ~ .5 .5
playsound wl:engine block @a ~ ~ ~ .5 .6
particle minecraft:smoke ~.3 ~1.2 ~-.3 .05 .1 .05 .01 4
execute if score #beat wl.v matches 0 if entity @a[distance=..48,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:power/noise
