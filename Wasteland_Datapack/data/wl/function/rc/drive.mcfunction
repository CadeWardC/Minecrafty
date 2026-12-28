execute if score #f wl.v matches 1 if score @s wl.gs matches ..9 run scoreboard players add @s wl.gs 1
execute if score #f wl.v matches -1 if score @s wl.gs matches -3.. run scoreboard players remove @s wl.gs 1
execute if score #f wl.v matches 0 if score @s wl.gs matches 1.. run scoreboard players remove @s wl.gs 1
execute if score #f wl.v matches 0 if score @s wl.gs matches ..-1 run scoreboard players add @s wl.gs 1

execute unless entity @e[type=minecraft:pig,tag=wl.my,limit=1] run return run function wl:gad/end
execute if score #up wl.v matches 1 if score @s wl.gt matches 10.. run return run function wl:rc/boom
execute as @e[type=minecraft:item_display,tag=wl.my,limit=1] at @s run function wl:rc/turn
# sine and cosine of where it looks, speed in 1/1000 blocks
execute store result score #y wl.v run data get entity @e[type=minecraft:item_display,tag=wl.my,limit=1] Rotation[0] 10
scoreboard players set #3600 wl.v 3600
scoreboard players operation #y wl.v %= #3600 wl.v
execute store result storage wl:gad m.s int 1 run scoreboard players get #y wl.v
scoreboard players add #y wl.v 900
scoreboard players operation #y wl.v %= #3600 wl.v
execute store result storage wl:gad m.c int 1 run scoreboard players get #y wl.v
function wl:car/sincos with storage wl:gad m
scoreboard players operation #s wl.v = @s wl.gs
scoreboard players set #k wl.v 40
scoreboard players operation #s wl.v *= #k wl.v
# too far away: the signal is gone, only back works
scoreboard players set #far wl.v 0
execute at @e[type=minecraft:pig,tag=wl.my,limit=1] rotated as @e[type=minecraft:item_display,tag=wl.my,limit=1] rotated ~ 0 positioned ^ ^ ^1 unless entity @e[type=minecraft:mannequin,tag=wl.my,distance=..64] run scoreboard players set #far wl.v 1
execute if score #far wl.v matches 1 if score #s wl.v matches 1.. run scoreboard players set @s wl.gs 0
execute if score #far wl.v matches 1 if score #s wl.v matches 1.. run scoreboard players set #s wl.v 0
scoreboard players operation #sin wl.v *= #s wl.v
scoreboard players operation #cos wl.v *= #s wl.v
data modify storage wl:gad v set value [0d,0d,0d]
execute store result storage wl:gad v[0] double -.000001 run scoreboard players get #sin wl.v
execute store result storage wl:gad v[2] double .000001 run scoreboard players get #cos wl.v
data modify storage wl:gad v[1] set from entity @e[type=minecraft:pig,tag=wl.my,limit=1] Motion[1]
data modify entity @e[type=minecraft:pig,tag=wl.my,limit=1] Motion set from storage wl:gad v
execute at @e[type=minecraft:pig,tag=wl.my,limit=1] run tp @e[type=minecraft:item_display,tag=wl.my,limit=1] ~ ~0.45 ~
execute at @e[type=minecraft:pig,tag=wl.my,limit=1] unless score @s wl.gs matches 0 if predicate wl:one_in_4 run playsound minecraft:entity.phantom.flap player @a ~ ~ ~ .5 2
execute if score #far wl.v matches 1 run return run title @s actionbar {"text": "The signal ends here", "color": "red"}
execute if score #r wl.v matches 3 run title @s actionbar ["",{"text": "Battery ", "color": "gray"},{score:{name:"@s",objective:"wl.bat"},color:"green"},{"text": " s   ", "color": "gray"},{"text": "W S A D", "color": "yellow"},{"text": " drive   ", "color": "gray"},{"text": "Space", "color": "yellow"},{"text": " BOOM", "color": "red"},{"text": "   ", "color": "gray"},{"text": "Sneak", "color": "yellow"},{"text": " stop", "color": "gray"}]
execute if score #r wl.v matches 13 run title @s actionbar ["",{"text": "Battery ", "color": "gray"},{score:{name:"@s",objective:"wl.bat"},color:"green"},{"text": " s   ", "color": "gray"},{"text": "W S A D", "color": "yellow"},{"text": " drive   ", "color": "gray"},{"text": "Space", "color": "yellow"},{"text": " BOOM", "color": "red"},{"text": "   ", "color": "gray"},{"text": "Sneak", "color": "yellow"},{"text": " stop", "color": "gray"}]
