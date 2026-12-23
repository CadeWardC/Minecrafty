scoreboard players set #sum wl.v 0
scoreboard players operation #sum wl.v += @s wl.gunplay
scoreboard players operation #sum wl.v += @s wl.scavenging
scoreboard players operation #sum wl.v += @s wl.building
scoreboard players operation #sum wl.v += @s wl.driving
scoreboard players operation #sum wl.v += @s wl.mechanics
scoreboard players operation #days wl.v = @s wl.lived
scoreboard players operation #days wl.v /= #24000 wl.v
function wl:skill/reset
execute store result storage wl:skill p.i int 1 run random value 0..23
function wl:skill/pick_name with storage wl:skill p
title @s times 10 70 20
title @s subtitle [{"text": "You are now ", "color": "gray"},{"storage":"wl:skill","nbt":"p.name","interpret":true,"color":"yellow"}]
title @s title {"text": "A new person", "color": "gold"}
tellraw @s [{"text": "Days your last one survived: ", "color": "gray"},{"score":{"name":"#days","objective":"wl.v"},"color":"white"},{"text": ". Skill levels lost: ", "color": "gray"},{"score":{"name":"#sum","objective":"wl.v"},"color":"white"},{"text": ". Your base and your partner are still out there.", "color": "gray"}]
