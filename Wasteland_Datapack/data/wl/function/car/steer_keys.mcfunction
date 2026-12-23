scoreboard players operation #by wl.v = #rate wl.v
scoreboard players operation #by wl.v *= #turn wl.v
execute if score @s wl.spd matches ..-1 run scoreboard players operation #by wl.v *= #-1 wl.v
execute store result storage wl:car t.by float .1 run scoreboard players get #by wl.v
execute as @a[tag=wl.driver,limit=1] at @s run function wl:car/view with storage wl:car t
