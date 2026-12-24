scoreboard players set #sum wl.v 0
scoreboard players set #paid_gunplay wl.v 0
scoreboard players set #paid_melee wl.v 0
scoreboard players set #paid_stealth wl.v 0
scoreboard players set #paid_medic wl.v 0
scoreboard players set #paid_scavenging wl.v 0
scoreboard players set #paid_digging wl.v 0
scoreboard players set #paid_building wl.v 0
scoreboard players set #paid_driving wl.v 0
scoreboard players set #paid_mechanics wl.v 0
execute store result score #hits wl.v run random value 3..5
function wl:skill/pay
scoreboard players set @s wl.show 0
scoreboard players set @s wl.skill 0
scoreboard players set @s wl.got 0
scoreboard players set @s wl.died 0
scoreboard players set @s wl.on_melee 0
scoreboard players set @s wl.on_digging 0
scoreboard players operation #days wl.v = @s wl.lived
scoreboard players operation #days wl.v /= #24000 wl.v
scoreboard players set @s wl.lived 0
title @s times 10 70 20
execute if score #sum wl.v matches 0 run title @s subtitle {"text": "You had no skill levels to lose", "color": "gray"}
execute if score #sum wl.v matches 1 run title @s subtitle {"text": "It cost you 1 skill level", "color": "gray"}
execute if score #sum wl.v matches 2.. run title @s subtitle [{"text": "It cost you ", "color": "gray"},{"score":{"name":"#sum","objective":"wl.v"},"color":"white"},{"text": " skill levels", "color": "gray"}]
title @s title {"text": "You died", "color": "red"}
tellraw @s [{"text": "Days survived: ", "color": "gray"},{"score":{"name":"#days","objective":"wl.v"},"color":"white"},{"text": ". Your gear is where you died.", "color": "gray"}]
