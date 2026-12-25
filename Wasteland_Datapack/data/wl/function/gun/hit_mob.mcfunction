# only living, not yet dead things
execute if score #bodies wl.v matches ..0 run return 0
execute unless data entity @s {DeathTime:0s} run return 0
tag @s add wl.hit
scoreboard players set #blocked wl.v 0
execute if entity @s[tag=wl.riot] unless score #kind wl.v matches 3 run function wl:mob/shield_shot
execute if score #blocked wl.v matches 1 if score #kind wl.v matches 2 run function wl:mob/shock
execute if score #blocked wl.v matches 1 run return run scoreboard players set #bodies wl.v 0
scoreboard players remove #bodies wl.v 1
scoreboard players operation #d wl.v = #dmg wl.v
execute if score #left wl.v <= #far wl.v run scoreboard players operation #d wl.v /= #2 wl.v
# 1.4 blocks lower is still inside the body: that was the head
scoreboard players set #head wl.v 0
execute if entity @s[type=#wl:has_head] positioned ~ ~-1.4 ~ positioned ~-.99 ~-.99 ~-.99 if entity @s[dx=0,dy=0,dz=0] positioned ~.99 ~.99 ~.99 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set #head wl.v 1
execute if score #head wl.v matches 1 run scoreboard players operation #d wl.v *= #2 wl.v
execute if score #head wl.v matches 1 run scoreboard players set #hitmark wl.v 2
execute if score #hitmark wl.v matches 0 run scoreboard players set #hitmark wl.v 1
execute if score #kind wl.v matches 3 if entity @s[tag=wl.hard] run function wl:gun/hard
# it did not see that coming. The first bullet that hits pays, pellets of one shot count once
execute if entity @s[type=#wl:diggers] run function wl:gun/ambush
# skill XP: the health this takes off a monster
execute if entity @s[type=#wl:hostile,tag=!wl.pet] store result score #h wl.v run data get entity @s Health 100
execute if entity @s[type=#wl:hostile,tag=!wl.pet] if score #h wl.v > #d wl.v run scoreboard players operation #h wl.v = #d wl.v
execute if entity @s[type=#wl:hostile,tag=!wl.pet] run scoreboard players operation #gx wl.v += #h wl.v
execute store result storage wl:gun d.n double 0.01 run scoreboard players get #d wl.v
data modify storage wl:gun d.type set from storage wl:gun s.type
function wl:gun/hurt with storage wl:gun d
execute if data storage wl:gun h{ch:"lucky_charm"} if entity @s[type=#wl:hostile,tag=!wl.pet] unless data entity @s {DeathTime:0s,Health:0f} run tag @s add wl.lives
execute if data storage wl:gun h{ch:"lucky_charm"} if entity @s[type=#wl:hostile,tag=!wl.pet,tag=!wl.lives] run function wl:gun/charm
tag @s remove wl.lives
execute if score #kind wl.v matches 1 run data modify entity @s Fire set value 100s
execute if score #kind wl.v matches 2 run function wl:mob/shock
particle minecraft:damage_indicator ~ ~ ~ .1 .1 .1 .1 2
