execute unless score #turn wl.v matches 0 run scoreboard players operation #to wl.v = #turn wl.v
execute unless score #turn wl.v matches 0 run scoreboard players operation #to wl.v *= #1000 wl.v
execute unless score #turn wl.v matches 0 if score @s wl.spd matches ..-1 if entity @s[tag=!wl.up] run scoreboard players operation #to wl.v *= #-1 wl.v
scoreboard players set #v wl.v 0
scoreboard players operation #r wl.v = @s wl.str
scoreboard players operation #by wl.v = #rate wl.v
scoreboard players operation #j wl.v = #swing wl.v
scoreboard players set #k wl.v 6
execute if entity @s[tag=wl.plane] run scoreboard players set #k wl.v 12
function wl:car/ease
scoreboard players operation @s wl.str = #r wl.v
scoreboard players operation #by wl.v = #v wl.v
scoreboard players operation @s wl.yaw += #by wl.v
scoreboard players operation @s wl.yaw %= #3600 wl.v
execute if score #turn wl.v matches 0 run return 0
execute store result storage wl:car t.by float .1 run scoreboard players get #by wl.v
execute as @a[tag=wl.driver,limit=1] at @s run function wl:car/view with storage wl:car t
