function wl:skill/need_scavenging
scoreboard players operation #pct wl.v = @s wl.scavenging_xp
scoreboard players operation #pct wl.v *= #100 wl.v
scoreboard players operation #pct wl.v /= #need wl.v
data modify storage wl:skill t merge value {name:"Scavenging",col:"green"}
execute store result storage wl:skill t.lv int 1 run scoreboard players get @s wl.scavenging
execute store result storage wl:skill t.pct int 1 run scoreboard players get #pct wl.v
execute store result storage wl:skill t.got int 1 run scoreboard players get @s wl.got
function wl:skill/info with storage wl:skill t
