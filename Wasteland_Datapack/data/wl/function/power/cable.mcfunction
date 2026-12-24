execute if entity @s[tag=!wl.m] run function wl:power/join
scoreboard players set #from wl.v 0
scoreboard players operation #from wl.v = @a[tag=wl.who,limit=1] wl.from
execute if score #from wl.v = @s wl.id run return run function wl:power/put_away
execute as @e[type=minecraft:item_display,tag=wl.m,distance=..64] if score @s wl.id = #from wl.v run tag @s add wl.other
execute unless entity @e[type=minecraft:item_display,tag=wl.other,distance=..64] run return run function wl:power/begin
function wl:power/finish
tag @e[type=minecraft:item_display,tag=wl.other] remove wl.other
