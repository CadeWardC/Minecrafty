execute store result score #hx wl.v run data get entity @s Pos[0] 1000
execute store result score #hz wl.v run data get entity @s Pos[2] 1000
kill @e[type=minecraft:marker,tag=wl.hit]
execute store result score #t wl.v run data get entity @e[type=minecraft:item_display,tag=wl.me,limit=1] Pos[0] 1000
scoreboard players operation #hx wl.v -= #t wl.v
execute store result score #t wl.v run data get entity @e[type=minecraft:item_display,tag=wl.me,limit=1] Pos[2] 1000
scoreboard players operation #hz wl.v -= #t wl.v
scoreboard players set #-1 wl.v -1
scoreboard players operation #ax wl.v = #hx wl.v
execute if score #ax wl.v matches ..-1 run scoreboard players operation #ax wl.v *= #-1 wl.v
scoreboard players operation #az wl.v = #hz wl.v
execute if score #az wl.v matches ..-1 run scoreboard players operation #az wl.v *= #-1 wl.v
execute if score #ax wl.v > #az wl.v if score #hx wl.v matches 0.. run return run scoreboard players set #side wl.v 3
execute if score #ax wl.v > #az wl.v run return run scoreboard players set #side wl.v 1
execute if score #hz wl.v matches 0.. run return run scoreboard players set #side wl.v 0
scoreboard players set #side wl.v 2
