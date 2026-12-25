execute as @a[distance=..5] at @s run function wl:gad/charge
scoreboard players set #lifted wl.v 0
execute as @e[type=minecraft:pig,tag=wl.car,tag=wl.ev,tag=!wl.broken,distance=..5,scores={wl.spd=0},sort=nearest] at @s if score #lifted wl.v matches 0 run function wl:power/juice
