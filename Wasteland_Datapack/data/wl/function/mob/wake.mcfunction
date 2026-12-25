execute unless entity @s[tag=wl.asleep] run return 0
tag @s remove wl.asleep
attribute @s minecraft:follow_range base set 28
attribute @s minecraft:movement_speed base set 0.33
playsound minecraft:entity.zombie_villager.ambient hostile @a ~ ~ ~ 1.5 .6
particle minecraft:angry_villager ~ ~1.9 ~ .2 .1 .2 0 3
execute unless entity @p[distance=..32,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run return 0
tag @p[distance=..32,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] add wl.hunted
function wl:horde/hunt
tag @a[tag=wl.hunted] remove wl.hunted
