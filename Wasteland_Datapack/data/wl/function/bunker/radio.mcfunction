execute if entity @s[tag=!wl.on] run return run title @a[tag=wl.who] actionbar {"text": "The radio needs power. Run a cable to it", "color": "yellow"}
execute store result score #now wl.v run time query gametime
scoreboard players operation #age wl.v = #now wl.v
scoreboard players operation #age wl.v -= #bk_t wl.v
scoreboard players set #new wl.v 0
execute if score #bk wl.v matches 0 run scoreboard players set #new wl.v 1
execute if score #bk wl.v matches 3 if score #age wl.v matches 24000.. run scoreboard players set #new wl.v 1
execute if score #bk wl.v matches 1..2 if score #age wl.v matches 72000.. run scoreboard players set #new wl.v 1
execute if score #new wl.v matches 1 unless predicate wl:overworld run return run title @a[tag=wl.who] actionbar {"text": "Only static down here", "color": "gray"}
execute if score #new wl.v matches 1 run function wl:bunker/pick
execute if score #bk wl.v matches 1..2 run return run function wl:bunker/tell
scoreboard players set #min wl.v 25199
scoreboard players operation #min wl.v -= #age wl.v
scoreboard players set #k wl.v 1200
scoreboard players operation #min wl.v /= #k wl.v
playsound minecraft:block.lava.extinguish block @a ~ ~ ~ .3 1.8
title @a[tag=wl.who] actionbar ["",{"text": "Only static. Try again in ", "color": "gray"},{score:{name:"#min",objective:"wl.v"},color:"white"},{"text": " min", "color": "gray"}]
