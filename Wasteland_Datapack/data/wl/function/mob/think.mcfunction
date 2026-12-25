execute if entity @s[tag=wl.asleep] run return run function wl:mob/doze
scoreboard players set #seen wl.v 0
execute on target if entity @s[type=minecraft:player,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:mob/prey
# seeing its player keeps it going. That is checked every 5 seconds, so hiding long enough works
execute if score #seen wl.v matches 1 if score @s wl.chase matches ..80 run function wl:mob/look
execute if score #seen wl.v matches 1 unless score @s wl.chase matches 1.. run return run tag @a[tag=wl.prey] remove wl.prey
execute if score #seen wl.v matches 0 unless score @s wl.chase matches 1.. run return 0
execute if score #seen wl.v matches 0 run return run function wl:mob/remember
scoreboard players remove @s wl.chase 1
scoreboard players remove @s[scores={wl.pw=1..}] wl.pw 1
execute if entity @s[tag=wl.spitter] run function wl:mob/spitter
execute if entity @s[tag=wl.tank] run function wl:mob/tank
execute if entity @s[tag=wl.screamer] run function wl:mob/screamer
execute store result score #x wl.v run data get entity @s Pos[0] 10
execute store result score #y wl.v run data get entity @s Pos[1] 10
execute store result score #z wl.v run data get entity @s Pos[2] 10
scoreboard players operation @s wl.x -= #x wl.v
scoreboard players operation @s wl.y -= #y wl.v
scoreboard players operation @s wl.z -= #z wl.v
execute if score #grief wl.v matches 1 if entity @s[tag=!wl.tread] if score @s wl.x matches -3..3 if score @s wl.y matches -3..3 if score @s wl.z matches -3..3 run function wl:mob/dig
scoreboard players operation @s wl.x = #x wl.v
scoreboard players operation @s wl.y = #y wl.v
scoreboard players operation @s wl.z = #z wl.v
tag @a[tag=wl.prey] remove wl.prey
