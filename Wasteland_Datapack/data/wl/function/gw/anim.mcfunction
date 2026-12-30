scoreboard players add @s wl.gt 1
scoreboard players operation #g wl.v = @s wl.gid
scoreboard players set #near wl.v 0
execute as @a[distance=..12] if score @s wl.gid = #g wl.v run scoreboard players set #near wl.v 1
execute if score #near wl.v matches 0 run return run function wl:gw/stop
execute if score @s wl.made matches 84 run return run function wl:gw/anim_84
execute if score @s wl.made matches 85 run return run function wl:gw/anim_85
execute if score @s wl.made matches 86 run return run function wl:gw/anim_86
execute if score @s wl.made matches 87 run return run function wl:gw/anim_87
execute if score @s wl.made matches 88 run return run function wl:gw/anim_88
execute if score @s wl.made matches 89 run return run function wl:gw/anim_89
execute if score @s wl.made matches 90 run return run function wl:gw/anim_90
execute if score @s wl.made matches 91 run return run function wl:gw/anim_91
function wl:gw/stop
