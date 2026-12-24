scoreboard players set #paid_driving wl.v 1
execute store result score #death wl.v run random value 40..60
scoreboard players operation #old wl.v = @s wl.driving
scoreboard players operation #m wl.v = @s wl.driving
scoreboard players operation #m wl.v *= #death wl.v
scoreboard players add #m wl.v 99
scoreboard players operation #m wl.v /= #100 wl.v
scoreboard players operation #sum wl.v += #m wl.v
scoreboard players operation @s wl.driving -= #m wl.v
scoreboard players set @s wl.driving_xp 0
tellraw @s [{"text": "Driving", "color": "aqua"},{"text": " drops from ", "color": "gray"},{"score":{"name":"#old","objective":"wl.v"},"color":"white"},{"text": " to ", "color": "gray"},{"score":{"name":"@s","objective":"wl.driving"},"color":"white"}]
