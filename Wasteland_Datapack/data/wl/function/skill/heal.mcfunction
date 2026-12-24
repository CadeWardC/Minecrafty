scoreboard players operation #h wl.v = #points wl.v
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @s wl.medic
scoreboard players add #m wl.v 1000
scoreboard players operation #h wl.v *= #m wl.v
scoreboard players operation #h wl.v /= #1000 wl.v
# longer: a point of health takes 25 ticks
scoreboard players operation #more wl.v = #h wl.v
scoreboard players operation #more wl.v -= #points wl.v
scoreboard players set #w wl.v 25
scoreboard players operation #more wl.v *= #w wl.v
scoreboard players set #w wl.v 10
scoreboard players operation #more wl.v /= #w wl.v
scoreboard players operation #time wl.v += #more wl.v
execute store result storage wl:skill a.s int .05 run scoreboard players get #time wl.v
execute if score #more wl.v matches 1.. at @s run function wl:skill/regen with storage wl:skill a
function wl:skill/missing
scoreboard players operation #h wl.v < #miss wl.v
scoreboard players operation #done wl.v = #h wl.v
scoreboard players set #share wl.v 10
scoreboard players operation #share wl.v *= @s wl.medic
scoreboard players operation #share wl.v *= #points wl.v
scoreboard players operation #share wl.v /= #1000 wl.v
tag @s add wl.me
execute if score #share wl.v matches 1.. at @s as @a[tag=!wl.me,distance=..6,gamemode=!creative,gamemode=!spectator] run function wl:skill/friend
tag @s remove wl.me
scoreboard players operation #xp wl.v = #done wl.v
scoreboard players set #w wl.v 3
scoreboard players operation #xp wl.v *= #w wl.v
scoreboard players set #w wl.v 10
scoreboard players operation #xp wl.v /= #w wl.v
execute if score #xp wl.v matches 1.. run function wl:skill/gain_medic
