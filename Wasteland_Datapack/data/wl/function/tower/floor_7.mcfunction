execute if score @s wl.f7 matches 1 at @e[type=minecraft:marker,tag=wl.p_tower_boss,distance=..70,limit=1] unless entity @e[type=minecraft:zombie,tag=wl.ontop,distance=..80] run return run execute as @e[type=minecraft:marker,tag=wl.this,distance=..80,limit=1] at @s run function wl:tower/won
execute if score @s wl.f7 matches 1 run return 0
scoreboard players set #in wl.v 0
execute at @e[type=minecraft:marker,tag=wl.p_tower_boss,distance=..70,limit=1] positioned ~-10 ~-1 ~-10 if entity @a[dx=19,dy=8,dz=19,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run scoreboard players set #in wl.v 1
execute if score #in wl.v matches 0 run return 0
scoreboard players set #ok wl.v 0
execute if score @s wl.f0 matches 9 if score @s wl.f1 matches 9 if score @s wl.f2 matches 9 if score @s wl.f3 matches 9 if score @s wl.f4 matches 9 if score @s wl.f5 matches 9 if score @s wl.f6 matches 9 run scoreboard players set #ok wl.v 1
execute if score #ok wl.v matches 0 run return run title @a[distance=..70,tag=wl.towered] actionbar {"text": "It waits until the floors below are clear", "color": "yellow"}
scoreboard players set @s wl.f7 1
execute store result score #r wl.v run random value 0..3
execute if score #r wl.v matches 0 at @e[type=minecraft:marker,tag=wl.p_tower_boss,distance=..70,limit=1] run function wl:spawn/butcher
execute if score #r wl.v matches 1 at @e[type=minecraft:marker,tag=wl.p_tower_boss,distance=..70,limit=1] run function wl:spawn/brood
execute if score #r wl.v matches 2 at @e[type=minecraft:marker,tag=wl.p_tower_boss,distance=..70,limit=1] run function wl:spawn/jugger
execute if score #r wl.v matches 3 at @e[type=minecraft:marker,tag=wl.p_tower_boss,distance=..70,limit=1] run function wl:spawn/storm
execute at @e[type=minecraft:marker,tag=wl.p_tower_boss,distance=..70,limit=1] run tag @e[type=minecraft:zombie,tag=wl.boss,distance=..4] add wl.ontop
execute as @e[type=minecraft:zombie,tag=wl.ontop,distance=..80] run function wl:mob/remember
tellraw @a[distance=..70] [{"text": "You are not alone up here.", "color": "dark_red", "bold": true}]
