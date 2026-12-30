scoreboard players operation @s wl.bt = #beat wl.v
scoreboard players set #go wl.v 1
execute align xyz positioned ~.5 ~.5 ~.5 if entity @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.1,scores={wl.mode=1}] run scoreboard players set #go wl.v 0
scoreboard players set #top wl.v 1
execute align xyz positioned ~.5 ~1.5 ~.5 if entity @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.1,limit=1] run scoreboard players set #top wl.v 0
scoreboard players set #low wl.v 1
execute align xyz positioned ~.5 ~-.5 ~.5 if entity @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.1,limit=1] run scoreboard players set #low wl.v 0
execute store result score #y wl.v run data get entity @s Pos[1] 1000
scoreboard players operation #y wl.v %= #1000 wl.v
# is there room to step out
scoreboard players set #exit wl.v 0
execute if block ^ ^1 ^.6 #wl:walk_through if block ^ ^.02 ^.6 #wl:walk_through run scoreboard players set #exit wl.v 1
execute if score #y wl.v matches 480.. if block ^ ^1 ^.6 #wl:walk_through if block ^ ^.02 ^.6 minecraft:petrified_oak_slab run scoreboard players set #exit wl.v 1
execute if entity @s[type=minecraft:player] run return run function wl:belt/lift_me
data modify storage wl:belt m set value [0d,0d,0d]
function wl:belt/mid_x
function wl:belt/mid_z
execute if score #go wl.v matches 1 if score #top wl.v matches 0 run data modify storage wl:belt m[1] set value 0.28d
execute if score #go wl.v matches 1 if score #top wl.v matches 1 if score #y wl.v matches ..560 run data modify storage wl:belt m[1] set value 0.28d
execute if score #go wl.v matches 1 if score #top wl.v matches 1 if score #y wl.v matches 561.. run data modify storage wl:belt m[1] set value .04d
execute if score #go wl.v matches 0 if score #low wl.v matches 0 run data modify storage wl:belt m[1] set value -0.25d
execute if score #go wl.v matches 0 if score #low wl.v matches 1 run data modify storage wl:belt m[1] set value -.04d
execute align xyz positioned ~.5 ~.5 ~.5 store result score #d wl.v run scoreboard players get @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.1,limit=1] wl.face
execute if score #go wl.v matches 1 if score #top wl.v matches 1 if score #exit wl.v matches 1 if score #y wl.v matches 200.. run function wl:belt/ahead
execute if score #go wl.v matches 0 if score #low wl.v matches 1 if score #exit wl.v matches 1 run function wl:belt/ahead
data modify entity @s Motion set from storage wl:belt m
data modify entity @s fall_distance set value 0d
