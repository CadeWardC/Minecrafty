function wl:skill/need_gunplay
scoreboard players operation #pct wl.v = @s wl.gunplay_xp
scoreboard players operation #pct wl.v *= #100 wl.v
scoreboard players operation #pct wl.v /= #need wl.v
data modify storage wl:skill t merge value {name:"Gunplay",col:"red"}
execute store result storage wl:skill t.lv int 1 run scoreboard players get @s wl.gunplay
execute store result storage wl:skill t.pct int 1 run scoreboard players get #pct wl.v
execute store result storage wl:skill t.got int 1 run scoreboard players get @s wl.got
function wl:skill/info with storage wl:skill t
