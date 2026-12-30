execute unless score @s wl.slw matches 1 run return run function wl:gun/slow_begin
scoreboard players set #less wl.v -40
scoreboard players set #100 wl.v 100

execute store result score #x wl.v run data get entity @s Rotation[0] 100
scoreboard players operation #d wl.v = #x wl.v
scoreboard players operation #d wl.v -= @s wl.slx
scoreboard players operation @s wl.slx = #x wl.v
execute if score #d wl.v matches 18000.. run scoreboard players remove #d wl.v 36000
execute if score #d wl.v matches ..-18000 run scoreboard players add #d wl.v 36000
scoreboard players operation @s wl.ssx += #d wl.v
scoreboard players operation #m wl.v = @s wl.ssx
scoreboard players operation #m wl.v -= @s wl.scx
scoreboard players operation #m wl.v -= @s wl.srx
scoreboard players operation #m wl.v *= #less wl.v
scoreboard players operation #m wl.v /= #100 wl.v
scoreboard players operation #sx wl.v = #m wl.v
scoreboard players operation #sx wl.v -= @s wl.scx
scoreboard players operation @s wl.scx = #m wl.v
execute store result storage wl:gun sx.x double .01 run scoreboard players get #sx wl.v

execute store result score #y wl.v run data get entity @s Rotation[1] 100
scoreboard players operation #d wl.v = #y wl.v
scoreboard players operation #d wl.v -= @s wl.sly
scoreboard players operation @s wl.sly = #y wl.v
execute if score #d wl.v matches 18000.. run scoreboard players remove #d wl.v 36000
execute if score #d wl.v matches ..-18000 run scoreboard players add #d wl.v 36000
scoreboard players operation @s wl.ssy += #d wl.v
scoreboard players operation #m wl.v = @s wl.ssy
scoreboard players operation #m wl.v -= @s wl.scy
scoreboard players operation #m wl.v -= @s wl.sry
scoreboard players operation #m wl.v *= #less wl.v
scoreboard players operation #m wl.v /= #100 wl.v
scoreboard players operation #sy wl.v = #m wl.v
scoreboard players operation #sy wl.v -= @s wl.scy
scoreboard players operation @s wl.scy = #m wl.v
execute store result storage wl:gun sy.y double .01 run scoreboard players get #sy wl.v

data modify storage wl:gun sx.y set from storage wl:gun sy.y
execute if score #sx wl.v matches 0 if score #sy wl.v matches 0 run return 0
function wl:gun/slow_turn with storage wl:gun sx
