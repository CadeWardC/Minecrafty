function wl:skill/need_digging
scoreboard players operation #pct wl.v = @s wl.digging_xp
scoreboard players operation #pct wl.v *= #100 wl.v
scoreboard players operation #pct wl.v /= #need wl.v
data modify storage wl:skill t merge value {name:"Digging",col:"dark_aqua"}
execute store result storage wl:skill t.lv int 1 run scoreboard players get @s wl.digging
execute store result storage wl:skill t.pct int 1 run scoreboard players get #pct wl.v
execute store result storage wl:skill t.got int 1 run scoreboard players get @s wl.got
function wl:skill/info with storage wl:skill t
