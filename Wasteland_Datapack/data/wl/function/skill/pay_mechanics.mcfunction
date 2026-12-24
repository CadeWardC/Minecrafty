scoreboard players set #paid_mechanics wl.v 1
execute store result score #death wl.v run random value 40..60
scoreboard players operation #old wl.v = @s wl.mechanics
scoreboard players operation #m wl.v = @s wl.mechanics
scoreboard players operation #m wl.v *= #death wl.v
scoreboard players add #m wl.v 99
scoreboard players operation #m wl.v /= #100 wl.v
scoreboard players operation #sum wl.v += #m wl.v
scoreboard players operation @s wl.mechanics -= #m wl.v
scoreboard players set @s wl.mechanics_xp 0
tellraw @s [{"text": "Mechanics", "color": "gold"},{"text": " drops from ", "color": "gray"},{"score":{"name":"#old","objective":"wl.v"},"color":"white"},{"text": " to ", "color": "gray"},{"score":{"name":"@s","objective":"wl.mechanics"},"color":"white"}]
