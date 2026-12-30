scoreboard players remove @s wl.mt 1
execute if entity @s[tag=wl.m_charge] run function wl:boss/charge
execute if entity @s[tag=wl.m_slam] run function wl:boss/slam
execute if score @s wl.mt matches 1.. run return 0
tag @s remove wl.busy
tag @s remove wl.m_charge
tag @s remove wl.m_slam
tag @a[tag=wl.rammed] remove wl.rammed
attribute @s minecraft:movement_speed modifier remove wl:busy
