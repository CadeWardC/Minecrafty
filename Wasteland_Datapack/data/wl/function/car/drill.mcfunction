execute if score @s wl.dig matches 1.. run scoreboard players remove @s wl.dig 1
execute if score @s wl.dig matches 1.. run return run function wl:car/drilling
execute unless score #gas wl.v matches 1 run return 0
execute unless score @s wl.hp matches 1.. run return 0
execute if entity @a[tag=wl.driver,tag=wl.safe] run return 0
scoreboard players set #dug wl.v 0
scoreboard players set #hard wl.v 0
execute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw
data modify storage wl:car y.x set from entity @s Pos[0]
data modify storage wl:car y.y set from entity @s Pos[1]
data modify storage wl:car y.z set from entity @s Pos[2]
execute if score #lookp wl.v matches 300.. run function wl:car/drill_down with storage wl:car y
execute if score #lookp wl.v matches ..-300 run function wl:car/drill_up with storage wl:car y
execute if score #lookp wl.v matches -299..299 run function wl:car/drill_on with storage wl:car y
execute if score #dug wl.v matches 0 run return run scoreboard players set @s wl.dig 0
execute as @e[type=minecraft:item,distance=..4,tag=!wl.dugup] run function wl:car/hand_over
scoreboard players set @s wl.dig 8
execute if score #hard wl.v matches 1.. run scoreboard players set @s wl.dig 15
execute if score #hard wl.v matches 1.. run tag @s add wl.slow
execute if score #hard wl.v matches 0 run tag @s remove wl.slow
# what it costs
scoreboard players operation #a wl.v = #dug wl.v
scoreboard players set #k wl.v 400
scoreboard players operation #a wl.v *= #k wl.v
scoreboard players operation @s wl.fuel -= #a wl.v
execute if score @s wl.fuel matches ..-1 run scoreboard players set @s wl.fuel 0
scoreboard players operation @s wl.bore += #dug wl.v
scoreboard players operation #a wl.v = @s wl.bore
scoreboard players set #k wl.v 6
scoreboard players operation #a wl.v /= #k wl.v
scoreboard players operation @s wl.bore %= #k wl.v
scoreboard players operation @s wl.hp -= #a wl.v
execute if score @s wl.hp matches ..0 run playsound wl:crash block @a ~ ~ ~ 1.5 .7
playsound minecraft:block.grindstone.use block @a ~ ~ ~ .7 .6
playsound minecraft:block.deepslate.break block @a ~ ~ ~ 1 .7
function wl:car/drilling
