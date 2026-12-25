scoreboard players operation #a wl.v = @s wl.spd
execute if score #a wl.v matches ..-1 run scoreboard players operation #a wl.v *= #-1 wl.v
scoreboard players operation #a wl.v += #900 wl.v
scoreboard players operation @s wl.snd -= #a wl.v
execute if score @s wl.snd matches 1.. run return 0
scoreboard players set @s wl.snd 16800
execute store result storage wl:car e.p float .00083 run scoreboard players get #a wl.v
data modify storage wl:car e.s set value "engine"
execute if entity @s[tag=wl.ev] run data modify storage wl:car e.s set value "whine"
execute if entity @s[tag=wl.heli] run data modify storage wl:car e merge value {s:"heli",p:1f}
execute if entity @s[tag=wl.plane] run data modify storage wl:car e.s set value "prop"
function wl:car/engine_play with storage wl:car e
