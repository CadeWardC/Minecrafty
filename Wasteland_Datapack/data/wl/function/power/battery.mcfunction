scoreboard players set #min wl.v -1
execute as @e[type=minecraft:pig,tag=wl.car,tag=wl.ev,tag=!wl.broken,distance=..5,scores={wl.spd=0},sort=nearest,limit=1] run function wl:power/battery_of
