scoreboard players set #fed wl.v 1
execute if score @s wl.many matches 1.. unless score @s wl.job matches 7 run return run function wl:power/busy
execute store result score #c wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"empty_can"}] 0
execute if score #c wl.v matches 0 run return run title @a[tag=wl.who] actionbar {"text": "Bring an Empty Fuel Can for every 8 Coal", "color": "yellow"}
execute store result score #n wl.v run clear @a[tag=wl.who,limit=1] #minecraft:coals 0
scoreboard players set #t wl.v 64
scoreboard players operation #t wl.v -= @s wl.many
scoreboard players operation #n wl.v < #t wl.v
scoreboard players set #k wl.v 8
scoreboard players operation #n wl.v /= #k wl.v
scoreboard players operation #n wl.v < #c wl.v
execute store result storage wl:pw c.m int 1 run scoreboard players get #n wl.v
scoreboard players operation #n wl.v *= #k wl.v
execute if score #n wl.v matches ..0 if score @s wl.many matches 1.. run return run title @a[tag=wl.who] actionbar {"text": "It is full", "color": "yellow"}
execute if score #n wl.v matches ..0 run return run title @a[tag=wl.who] actionbar {"text": "It takes 8 at a time", "color": "yellow"}
execute store result storage wl:pw c.n int 1 run scoreboard players get #n wl.v
function wl:power/take_7 with storage wl:pw c
scoreboard players set @s wl.job 7
scoreboard players operation @s wl.many += #n wl.v
playsound minecraft:block.anvil.land block @a ~ ~ ~ .3 1.6
function wl:power/tell
