execute unless block ~ ~ ~ #wl:walk_through run return 0
function wl:spawn/runner
execute as @e[type=minecraft:zombie,distance=..1.2,tag=!wl.boss,tag=!wl.brood] run function wl:boss/child
