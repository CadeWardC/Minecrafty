execute if entity @s[tag=!wl.m] run function wl:power/join
scoreboard players set #from wl.v 0
scoreboard players operation #from wl.v = @a[tag=wl.who,limit=1] wl.zf
execute if score #from wl.v = @s wl.id run return run function wl:zip/put_away
execute as @e[type=minecraft:item_display,tag=wl.d_pole,distance=..90] if score @s wl.id = #from wl.v run tag @s add wl.other
execute unless entity @e[type=minecraft:item_display,tag=wl.other,distance=..90] run return run function wl:zip/begin
function wl:zip/finish
tag @e[type=minecraft:item_display,tag=wl.other] remove wl.other
