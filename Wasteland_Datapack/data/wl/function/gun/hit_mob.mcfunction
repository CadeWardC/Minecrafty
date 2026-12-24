# only living, not yet dead things
execute if score #bodies wl.v matches ..0 run return 0
execute unless data entity @s {DeathTime:0s} run return 0
tag @s add wl.hit
scoreboard players remove #bodies wl.v 1
scoreboard players operation #d wl.v = #dmg wl.v
execute if score #left wl.v <= #far wl.v run scoreboard players operation #d wl.v /= #2 wl.v
# 1.4 blocks lower is still inside the body: that was the head
scoreboard players set #head wl.v 0
execute if entity @s[type=#wl:has_head] positioned ~ ~-1.4 ~ positioned ~-.99 ~-.99 ~-.99 if entity @s[dx=0,dy=0,dz=0] positioned ~.99 ~.99 ~.99 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set #head wl.v 1
execute if score #head wl.v matches 1 run scoreboard players operation #d wl.v *= #2 wl.v
execute if score #head wl.v matches 1 run scoreboard players set #hitmark wl.v 2
execute if score #hitmark wl.v matches 0 run scoreboard players set #hitmark wl.v 1
# it did not see that coming. The first bullet that hits pays, pellets of one shot count once
execute if entity @s[type=#wl:diggers] run function wl:gun/ambush
# skill XP: the health this takes off a monster
execute if entity @s[type=#wl:hostile] store result score #h wl.v run data get entity @s Health 100
execute if entity @s[type=#wl:hostile] if score #h wl.v > #d wl.v run scoreboard players operation #h wl.v = #d wl.v
execute if entity @s[type=#wl:hostile] run scoreboard players operation #gx wl.v += #h wl.v
execute store result storage wl:gun d.n double 0.01 run scoreboard players get #d wl.v
data modify storage wl:gun d.type set from storage wl:gun s.type
function wl:gun/hurt with storage wl:gun d
particle minecraft:damage_indicator ~ ~ ~ .1 .1 .1 .1 2
