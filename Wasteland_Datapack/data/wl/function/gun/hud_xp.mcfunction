function wl:skill/tail
execute store result storage wl:skill t.got int 1 run scoreboard players get @s wl.got
function wl:gun/hud_xp_show with storage wl:skill t
