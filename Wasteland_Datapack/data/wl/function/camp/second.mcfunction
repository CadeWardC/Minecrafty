execute unless score @s wl.stage matches 0.. run scoreboard players set @s wl.stage 0
execute store result score #diff wl.v run difficulty
execute if score #diff wl.v matches 0 run return 0
execute if score @s wl.stage matches 3 run return run function wl:camp/empty
execute if score @s wl.stage matches 0 run function wl:camp/wake
execute as @a[distance=..34,tag=!wl.camped,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:camp/hello
tag @a[distance=54..] remove wl.camped
execute unless entity @a[distance=..42,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run return 0
execute store result score #n wl.v if entity @e[type=minecraft:skeleton,tag=wl.camper,distance=..74]
execute if score @s wl.stage matches 1 if score #n wl.v matches ..8 run return run function wl:camp/help
execute if score @s wl.stage matches 2 if score #n wl.v matches 0 run return run function wl:camp/taken
execute if score @s wl.stage matches 2 if score #n wl.v matches 1.. as @a[distance=..34] run title @s actionbar [{"text": "Bandits left: ", "color": "gray"},{score:{name:"#n",objective:"wl.v"},color:"red"}]
