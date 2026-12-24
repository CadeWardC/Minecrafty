$scoreboard players operation #dug wl.v = @s wl.d_$(b)
$scoreboard players set @s wl.d_$(b) 0
scoreboard players operation #xp wl.v = #dug wl.v


function wl:skill/gain_digging
function wl:skill/find
