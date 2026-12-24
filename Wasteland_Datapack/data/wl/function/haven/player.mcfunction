scoreboard players set #in wl.v 0
execute positioned ~-24 ~-24 ~-24 if entity @e[type=minecraft:marker,tag=wl.haven,dx=47,dy=47,dz=47] run scoreboard players set #in wl.v 1
execute if score #in wl.v matches 0 if entity @s[tag=wl.safe] run function wl:haven/leave
# adventure mode keeps people from building or breaking anything in here. Whoever had survival mode gets it back outside
execute if score #in wl.v matches 0 if score @s wl.calm matches 1 run function wl:haven/free
execute if score #in wl.v matches 0 run return 0
execute if entity @s[tag=!wl.safe] run function wl:haven/enter
execute if entity @s[gamemode=survival] run scoreboard players set @s wl.calm 1
execute if entity @s[gamemode=survival] run gamemode adventure @s
effect give @s minecraft:resistance 3 4 true
