function wl:beast/tick
execute as @e[type=#wl:diggers,tag=!wl.z] at @s run function wl:mob/new
execute as @e[type=minecraft:zombie,tag=wl.bomber,tag=!wl.boomed] at @s run function wl:mob/bomber
execute as @e[type=minecraft:item_display,tag=wl.fusebox] run function wl:mob/fusebox
execute as @e[type=minecraft:item_display,tag=wl.shot] at @s run function wl:mob/shot
execute if entity @e[type=minecraft:item_display,tag=wl.rope,limit=1] run function wl:rope/all
execute as @e[type=#wl:diggers,tag=wl.wet,tag=!wl.asleep,tag=!wl.tread] at @s run function wl:mob/water
execute as @e[type=minecraft:item_display,tag=wl.bomb] at @s run function wl:bomb/tick
execute as @e[type=minecraft:marker,tag=wl.put] at @s align xyz positioned ~.5 ~ ~.5 run function wl:dev/place
scoreboard players add #tick wl.v 1
execute if score #tick wl.v matches 20.. run scoreboard players set #tick wl.v 0
# every zombie thinks twice a second, a tenth of them each tick. All at once took 20 ms with a hundred of them
scoreboard players operation #turn wl.v = #tick wl.v
scoreboard players set #10 wl.v 10
scoreboard players operation #turn wl.v %= #10 wl.v
execute as @e[type=#wl:diggers,tag=wl.z] if score @s wl.turn = #turn wl.v at @s run function wl:mob/think
execute if score #tick wl.v matches 0 run function wl:undead/second
execute if score #tick wl.v matches 5 run function wl:undead/half
execute if score #tick wl.v matches 15 run function wl:undead/half
execute if score #tick wl.v matches 1 run function wl:undead/devices
execute if score #tick wl.v matches 3 run function wl:beast/half
execute if score #tick wl.v matches 13 run function wl:beast/half
execute if score #tick wl.v matches 6 run function wl:undead/devices
execute if score #tick wl.v matches 11 run function wl:undead/devices
execute if score #tick wl.v matches 16 run function wl:undead/devices
execute if score #tick wl.v matches 4 run function wl:power/gates
execute if score #tick wl.v matches 9 run function wl:power/sensors
execute if score #tick wl.v matches 19 run function wl:power/sensors
execute if score #tick wl.v matches 14 run function wl:power/gates
