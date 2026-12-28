# where the body is, to come back to
execute store result storage wl:gad t.pid int 1 run scoreboard players get @s wl.pid
data modify storage wl:gad t.x set from entity @s Pos[0]
data modify storage wl:gad t.y set from entity @s Pos[1]
data modify storage wl:gad t.z set from entity @s Pos[2]
data modify storage wl:gad t.yaw set from entity @s Rotation[0]
data modify storage wl:gad t.pitch set from entity @s Rotation[1]
data modify storage wl:gad t.dim set from entity @s Dimension
function wl:gad/keep with storage wl:gad t
execute store result score @s wl.gm run data get entity @s playerGameType
scoreboard players set @s wl.gt 0
scoreboard players set @s wl.gs 0
scoreboard players set @s wl.gh 0
scoreboard players set @s wl.gw 0
summon minecraft:mannequin ~ ~ ~ {Tags:["wl.gadget","wl.new","wl.stand"],Invulnerable:1b,immovable:1b,PersistenceRequired:1b,hide_description:1b}
tp @e[type=minecraft:mannequin,tag=wl.new,distance=..2] ~ ~ ~ ~ ~
data modify entity @e[type=minecraft:mannequin,tag=wl.new,distance=..2,limit=1] profile.id set from entity @s UUID
execute if score @s wl.gad matches 1 rotated ~ 0 positioned ~ ~.1 ~ run function wl:gad/car_out
execute if score @s wl.gad matches 2 rotated ~ 0 positioned ~ ~1.6 ~ run function wl:gad/drone_out
execute if score @s wl.gad matches 3 rotated ~ 0 positioned ~ ~1.6 ~ run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gadget","wl.new","wl.eye"],teleport_duration:1}
scoreboard players operation @e[tag=wl.gadget,tag=wl.new,distance=..6] wl.pid = @s wl.pid
tag @e[tag=wl.gadget,tag=wl.new,distance=..6] remove wl.new
tag @s add wl.remote
gamemode spectator
