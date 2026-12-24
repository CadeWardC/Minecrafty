execute store result score #x wl.v run data get entity @s Pos[0] 100
execute store result score #z wl.v run data get entity @s Pos[2] 100
scoreboard players operation @s wl.sx -= #x wl.v
scoreboard players operation @s wl.sz -= #z wl.v
scoreboard players set #far wl.v 0
execute unless score @s wl.sx matches -50..50 run scoreboard players set #far wl.v 1
execute unless score @s wl.sz matches -50..50 run scoreboard players set #far wl.v 1
scoreboard players operation @s wl.sx = #x wl.v
scoreboard players operation @s wl.sz = #z wl.v
execute if score #far wl.v matches 0 run return 0
execute unless predicate wl:sneaking run return 0
execute unless entity @e[type=#wl:diggers,distance=..20] run return 0
scoreboard players set #all wl.v 1
execute as @e[type=#wl:diggers,distance=..20] run function wl:skill/calm
execute if score #all wl.v matches 0 run return 0
scoreboard players set #xp wl.v 4
function wl:skill/gain_stealth
