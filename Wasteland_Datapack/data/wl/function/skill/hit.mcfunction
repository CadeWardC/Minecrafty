tag @s add wl.me
scoreboard players set #hit wl.v 0
scoreboard players operation #dealt wl.v = @s wl.dealt
scoreboard players set @s wl.dealt 0
execute as @e[type=#wl:hostile,tag=!wl.pet,distance=..8] run function wl:skill/was_hit
execute if score @s wl.k_zombie matches 1.. run scoreboard players set #hit wl.v 1
execute if score @s wl.k_husk matches 1.. run scoreboard players set #hit wl.v 1
execute if score @s wl.k_zombie_villager matches 1.. run scoreboard players set #hit wl.v 1
execute if score @s wl.k_drowned matches 1.. run scoreboard players set #hit wl.v 1
execute if score #hit wl.v matches 1 as @e[type=#wl:diggers,distance=..8,tag=wl.struck] at @s run function wl:skill/stab
tag @e[distance=..8,tag=wl.struck] remove wl.struck
execute if score #hit wl.v matches 1 run function wl:skill/swung
tag @s remove wl.me
