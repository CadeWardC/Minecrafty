function wl:skill/need_melee
scoreboard players operation #pct wl.v = @s wl.melee_xp
scoreboard players operation #pct wl.v *= #100 wl.v
scoreboard players operation #pct wl.v /= #need wl.v
data modify storage wl:skill t merge value {name:"Melee",col:"yellow"}
execute store result storage wl:skill t.lv int 1 run scoreboard players get @s wl.melee
execute store result storage wl:skill t.pct int 1 run scoreboard players get #pct wl.v
execute store result storage wl:skill t.got int 1 run scoreboard players get @s wl.got
function wl:skill/info with storage wl:skill t
