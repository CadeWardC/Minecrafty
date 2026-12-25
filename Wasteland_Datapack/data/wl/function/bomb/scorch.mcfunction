execute unless data entity @s {DeathTime:0s} run return 0
data modify entity @s Fire set value 100s
execute if entity @a[tag=wl.shooter,limit=1] run return run damage @s 2 wl:trap by @a[tag=wl.shooter,limit=1]
damage @s 2 wl:trap
