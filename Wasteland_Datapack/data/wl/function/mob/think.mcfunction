execute if predicate wl:wet run tag @s add wl.wet
execute if entity @s[tag=wl.asleep] run return run function wl:mob/doze
# it runs to a pipe bomb that beeps
execute if entity @s[tag=wl.lured] at @s if entity @e[type=minecraft:bat,tag=wl.lure,distance=..40] run return 0
execute if entity @s[tag=wl.lured] run attribute @s minecraft:follow_range base set 64
execute if entity @s[tag=wl.lured,tag=!wl.horde] unless score @s wl.chase matches 1.. run attribute @s minecraft:follow_range base set 28
execute if entity @s[tag=wl.lured] run tag @s remove wl.lured
scoreboard players set #seen wl.v 0
execute on target if entity @s[type=minecraft:player,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:mob/prey
# seeing its player keeps it going. That is checked every 5 seconds, so hiding long enough works
execute if score #seen wl.v matches 1 if score @s wl.chase matches ..80 run function wl:mob/look
execute if score #seen wl.v matches 1 unless score @s wl.chase matches 1.. run return run function wl:mob/calm
execute if score #seen wl.v matches 0 unless score @s wl.chase matches 1.. run return run function wl:mob/calm
execute if score #seen wl.v matches 0 run return run function wl:mob/remember
scoreboard players remove @s wl.chase 1
scoreboard players remove @s[scores={wl.pw=1..}] wl.pw 1
execute if entity @s[tag=wl.spitter] run function wl:mob/spitter
execute if entity @s[tag=wl.tank] run function wl:mob/tank
execute if entity @s[tag=wl.screamer] run function wl:mob/screamer
execute if entity @s[tag=wl.roper] run function wl:mob/roper
execute if entity @s[tag=wl.boss] run function wl:boss/think
# asking an entity for anything makes the game write all of it down, so only once
data modify storage wl:mob p set from entity @s Pos
execute store result score #x wl.v run data get storage wl:mob p[0] 10
execute store result score #y wl.v run data get storage wl:mob p[1] 10
execute store result score #z wl.v run data get storage wl:mob p[2] 10
scoreboard players operation @s wl.x -= #x wl.v
scoreboard players operation @s wl.y -= #y wl.v
scoreboard players operation @s wl.z -= #z wl.v
execute if score #grief wl.v matches 1 if entity @s[tag=!wl.tread] if score @s wl.x matches -3..3 if score @s wl.y matches -3..3 if score @s wl.z matches -3..3 run function wl:mob/dig
scoreboard players operation @s wl.x = #x wl.v
scoreboard players operation @s wl.y = #y wl.v
scoreboard players operation @s wl.z = #z wl.v
tag @a[tag=wl.prey] remove wl.prey
