# loud: whoever hears it comes to look
tag @p[distance=..48,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] add wl.hunted
execute as @e[type=#wl:diggers,tag=wl.z,distance=..32,tag=!wl.asleep,scores={wl.chase=..0},limit=3,sort=random] at @s run function wl:horde/hunt
tag @a[tag=wl.hunted] remove wl.hunted
