tag @s remove wl.fresh
tag @s add wl.far
attribute @s minecraft:follow_range base set 64
scoreboard players set @s wl.chase 270
damage @s 0.01 wl:nudge by @a[tag=wl.hunted,limit=1]
