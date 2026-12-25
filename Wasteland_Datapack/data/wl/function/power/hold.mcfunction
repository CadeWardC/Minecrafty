function wl:power/on
execute rotated as @s positioned ~ ~-.1 ~ run tp @e[type=#wl:diggers,tag=wl.z,tag=!wl.tank,tag=wl.tread,distance=..1.4,limit=1,sort=nearest] ~ ~ ~ ~ 0
