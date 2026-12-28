execute store result score #steel wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"steel"}] 0
execute store result score #engine wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"engine"}] 0
scoreboard players set #ok wl.v 0
execute if score #steel wl.v matches 12.. if score #engine wl.v matches 1.. run scoreboard players set #ok wl.v 1
execute if entity @a[tag=wl.who,gamemode=creative] run scoreboard players set #ok wl.v 1
execute if score #ok wl.v matches 0 run return run title @a[tag=wl.who] actionbar {"text": "Broken. Bring 12 Steel Ingot, 1 Engine", "color": "yellow"}
clear @a[tag=wl.who,gamemode=!creative] *[minecraft:custom_data~{wl:"steel"}] 12
clear @a[tag=wl.who,gamemode=!creative] *[minecraft:custom_data~{wl:"engine"}] 1
scoreboard players set @s wl.mode 1
playsound minecraft:block.anvil.use block @a ~ ~ ~ 1 .7
scoreboard players set #xp wl.v 50
execute as @a[tag=wl.who,limit=1] at @s run function wl:skill/gain_building
function wl:power/solve_now
execute if entity @s[tag=wl.on] run return run title @a[tag=wl.who] actionbar {"text": "Rebuilt. It is pumping", "color": "green"}
title @a[tag=wl.who] actionbar ["",{"text": "Rebuilt. ", "color": "green"},{"text": "Now it needs 40 W, run a cable to it", "color": "yellow"}]
