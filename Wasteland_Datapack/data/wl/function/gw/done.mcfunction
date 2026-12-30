scoreboard players operation #i wl.v = @s wl.made
function wl:gw/stop
execute unless score @s wl.made = #i wl.v run return 0
execute as @a[distance=..12] if score @s wl.gid = #g wl.v run tag @s add wl.who
execute if score @s wl.made matches 84 run function wl:gw/build_84
execute if score @s wl.made matches 85 run function wl:gw/build_85
execute if score @s wl.made matches 86 run function wl:gw/build_86
execute if score @s wl.made matches 87 run function wl:gw/build_87
execute if score @s wl.made matches 88 run function wl:gw/build_88
execute if score @s wl.made matches 89 run function wl:gw/build_89
execute if score @s wl.made matches 90 run function wl:gw/build_90
execute if score @s wl.made matches 91 run function wl:gw/build_91
tag @a[tag=wl.who] remove wl.who
scoreboard players set @s wl.made -99
function wl:gw/look
