scoreboard players operation #a wl.v = #tank wl.v
scoreboard players operation #a wl.v /= #100 wl.v
scoreboard players operation #f wl.v = @s wl.fuel
scoreboard players operation #f wl.v /= #a wl.v
execute store result storage wl:car h.f int 1 run scoreboard players get #f wl.v
scoreboard players operation #h wl.v = @s wl.hp
scoreboard players operation #h wl.v *= #100 wl.v
scoreboard players operation #h wl.v /= #full wl.v
execute store result storage wl:car h.h int 1 run scoreboard players get #h wl.v
function wl:car/what_fuel
function wl:car/gun_text
function wl:car/tell_show with storage wl:car h
