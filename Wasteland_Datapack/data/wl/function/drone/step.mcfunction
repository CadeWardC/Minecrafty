execute unless entity @e[type=minecraft:mannequin,tag=wl.my,distance=..64] run return run scoreboard players set #far wl.v 1
execute unless block ~-0.3 ~-0.25 ~-0.3 #wl:bullet_pass run return run scoreboard players set #bump wl.v 1
execute unless block ~-0.3 ~-0.25 ~0.3 #wl:bullet_pass run return run scoreboard players set #bump wl.v 1
execute unless block ~-0.3 ~0.2 ~-0.3 #wl:bullet_pass run return run scoreboard players set #bump wl.v 1
execute unless block ~-0.3 ~0.2 ~0.3 #wl:bullet_pass run return run scoreboard players set #bump wl.v 1
execute unless block ~0.3 ~-0.25 ~-0.3 #wl:bullet_pass run return run scoreboard players set #bump wl.v 1
execute unless block ~0.3 ~-0.25 ~0.3 #wl:bullet_pass run return run scoreboard players set #bump wl.v 1
execute unless block ~0.3 ~0.2 ~-0.3 #wl:bullet_pass run return run scoreboard players set #bump wl.v 1
execute unless block ~0.3 ~0.2 ~0.3 #wl:bullet_pass run return run scoreboard players set #bump wl.v 1
tp @s ~ ~ ~
