scoreboard players set #in wl.v 0
execute at @e[type=minecraft:marker,tag=wl.p_tower_zombie,distance=..70,scores={wl.fl=6}] positioned ~-3.5 ~-.5 ~-3.5 if entity @a[dx=6,dy=3,dz=6,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run scoreboard players set #in wl.v 1
execute if score @s wl.f6 matches 0 if score #in wl.v matches 0 run return 0
execute if score @s wl.f6 matches 0 run return run function wl:tower/wave_6
execute store result score #n wl.v if entity @e[type=#wl:diggers,tag=wl.in6,distance=..70]
execute if score #n wl.v matches 1..3 run scoreboard players add @s wl.left 1
execute if score #n wl.v matches 1..3 run effect give @e[type=#wl:diggers,tag=wl.in6,distance=..70] minecraft:glowing 3 0 true
# the last ones may not hide
execute if score @s wl.left matches 40.. if score #in wl.v matches 1 as @e[type=#wl:diggers,tag=wl.in6,distance=..70] at @e[type=minecraft:marker,tag=wl.p_tower_zombie,distance=..70,scores={wl.fl=6},sort=random,limit=1] run tp @s ~ ~ ~
execute if score @s wl.left matches 40.. run scoreboard players set @s wl.left 0
execute if score #n wl.v matches 1.. if score #in wl.v matches 1 run return run title @a[distance=..40,tag=wl.towered] actionbar [{"text": "Floor 7   ", "color": "gold"},{score:{name:"#n",objective:"wl.v"},color:"red"},{"text": " left", "color": "gray"}]
execute if score #n wl.v matches 1.. run return 0
execute if score @s wl.f6 matches ..2 if score #in wl.v matches 1 run return run function wl:tower/wave_6
execute if score @s wl.f6 matches 3.. run function wl:tower/clear_6
