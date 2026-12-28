scoreboard players operation #pid wl.v = @s wl.pid
scoreboard players add @s wl.gt 1
tag @e[tag=wl.my] remove wl.my
execute as @e[tag=wl.gadget] if score @s wl.pid = #pid wl.v run tag @s add wl.my
execute unless entity @e[type=minecraft:item_display,tag=wl.my,limit=1] run return run function wl:gad/end
# the client has to know the eye before it can look through it. Now and then again, in case the player came back from a crash
scoreboard players operation #r wl.v = @s wl.gt
scoreboard players operation #r wl.v %= #20 wl.v
execute if score #r wl.v matches 2 run spectate @e[type=minecraft:item_display,tag=wl.my,limit=1]
execute if score @s wl.gad matches 4 if score @s wl.gt matches 25.. run return run function wl:gad/end
execute if score @s wl.gad matches 4 run return 0
execute if score @s wl.gt matches 8.. if predicate wl:key_sneak run return run function wl:gad/leave
execute if score #r wl.v matches 10 at @e[type=minecraft:mannequin,tag=wl.my,limit=1] if entity @e[type=#wl:hostile,tag=!wl.pet,distance=..3] run return run function wl:gad/woken
# keys
scoreboard players set #f wl.v 0
execute if predicate wl:key_forward run scoreboard players add #f wl.v 1
execute if predicate wl:key_backward run scoreboard players remove #f wl.v 1
scoreboard players set #t wl.v 0
execute if predicate wl:key_right run scoreboard players add #t wl.v 1
execute if predicate wl:key_left run scoreboard players remove #t wl.v 1
scoreboard players set #up wl.v 0
execute if predicate wl:key_jump run scoreboard players set #up wl.v 1
scoreboard players set #dn wl.v 0
execute if predicate wl:key_sprint run scoreboard players set #dn wl.v 1
execute if score @s wl.gad matches 3 run return run function wl:cam/look
# a short tap turns a little, holding it turns faster
execute if score #t wl.v matches 0 run scoreboard players set @s wl.gh 0
execute unless score #t wl.v matches 0 run scoreboard players add @s wl.gh 1
scoreboard players operation #h wl.v = @s wl.gh
scoreboard players set #k wl.v 2
scoreboard players operation #h wl.v /= #k wl.v
scoreboard players add #h wl.v 1
execute if score #h wl.v matches 6.. run scoreboard players set #h wl.v 5
execute if score #r wl.v matches 0 run scoreboard players remove @s wl.bat 1
execute if score @s wl.bat matches ..0 run return run function wl:gad/empty
execute if score @s wl.gad matches 1 run return run function wl:rc/drive
function wl:drone/fly
