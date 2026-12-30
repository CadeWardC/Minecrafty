scoreboard players operation #id wl.v = @s wl.rope
execute as @e[type=minecraft:zombie,tag=wl.roping,distance=..30] if score @s wl.rope = #id wl.v run tag @s add wl.rz
execute as @a[tag=wl.roped,distance=..30,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] if score @s wl.rope = #id wl.v run tag @s add wl.rp
scoreboard players set #ok wl.v 0
scoreboard players remove @s wl.age 1
execute if score @s wl.age matches 1.. if entity @e[type=minecraft:zombie,tag=wl.rz,limit=1] if entity @a[tag=wl.rp,limit=1] run scoreboard players set #ok wl.v 1
# a shock, a car, or too close to pull any more
execute if score #ok wl.v matches 1 as @e[type=minecraft:zombie,tag=wl.rz,limit=1] if data entity @s active_effects[{id:"minecraft:slowness"}] run scoreboard players set #ok wl.v 0
execute if score #ok wl.v matches 1 as @a[tag=wl.rp,limit=1] on vehicle run scoreboard players set #ok wl.v 0
execute if score #ok wl.v matches 1 at @e[type=minecraft:zombie,tag=wl.rz,limit=1] if entity @a[tag=wl.rp,distance=..2.4] run scoreboard players set #ok wl.v 0
# four times a second: can it still see them?
scoreboard players add @s wl.pw 1
execute if score #ok wl.v matches 1 if score @s wl.pw matches 5.. run function wl:rope/look
execute if score #ok wl.v matches 1 if score @s wl.hp matches 4.. run scoreboard players set #ok wl.v 0
execute if score #ok wl.v matches 1 run function wl:rope/pull
execute if score #ok wl.v matches 0 run function wl:rope/cut
tag @e[type=minecraft:zombie,tag=wl.rz] remove wl.rz
tag @a[tag=wl.rp] remove wl.rp
