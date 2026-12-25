scoreboard players set #q wl.v 0
execute unless score @s wl.chase matches 1.. store result score #q wl.v run scoreboard players get @p[distance=..64,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] wl.stealth
# hardly to be heard in an electric car
execute unless score @s wl.chase matches 1.. if score #q wl.v matches ..49 as @p[distance=..64,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] if entity @s[tag=wl.hush] run scoreboard players set #q wl.v 50
execute if score #q wl.v = @s wl.quiet run return 0
scoreboard players operation @s wl.quiet = #q wl.v
attribute @s minecraft:follow_range modifier remove wl:quiet
execute if score #q wl.v matches 0 run return 0
scoreboard players set #m wl.v -10
scoreboard players operation #m wl.v *= #q wl.v
execute store result storage wl:mob q.v double .001 run scoreboard players get #m wl.v
function wl:mob/quiet with storage wl:mob q
