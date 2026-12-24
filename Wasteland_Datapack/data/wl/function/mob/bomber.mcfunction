execute if score @s wl.age matches 1.. run return run function wl:mob/fuse
execute if score @s wl.chase matches 1.. if entity @a[distance=..2.2,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:mob/light
