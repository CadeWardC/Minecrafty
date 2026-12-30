execute unless score @s wl.s0 matches 0 run return 0
execute unless entity @s[tag=wl.on,tag=!wl.via] run return 0
function wl:sort/route
