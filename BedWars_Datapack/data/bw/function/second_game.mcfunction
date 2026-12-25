scoreboard players add #time bw.v 1
function bw:time/check
execute unless score #state bw.v matches 3 run return 0
execute as @a[tag=bw.in,scores={bw.state=2}] run function bw:player/respawn_tick
execute as @a[tag=bw.in,scores={bw.state=1}] run function bw:second_player
scoreboard players add #pool bw.v 1
execute if score #pool bw.v matches 6.. run scoreboard players set #pool bw.v 1
execute as @a[tag=bw.in,scores={bw.milk=1..}] run scoreboard players remove @s bw.milk 1
# diamond and emerald islands
scoreboard players remove #dt bw.v 1
execute if score #dt bw.v matches ..0 run function bw:gen/diamond
scoreboard players remove #et bw.v 1
execute if score #et bw.v matches ..0 run function bw:gen/emerald
function bw:gen/labels
execute as @e[type=chest_minecart,tag=bw.cart] at @s run function bw:shop/cart_fill
execute as @a[tag=bw.in,scores={bw.state=1}] if items entity @s enderchest.* #bw:perma run function bw:gear/no_ender
execute at @e[type=marker,tag=bw.chest] if items block ~ ~ ~ container.* #bw:perma run function bw:gear/no_chest
# keep forges and generators free of player blocks
execute as @e[type=marker,tag=bw.gen] at @s run fill ~-1 ~ ~-1 ~1 ~2 ~1 air replace #bw:placeable
execute as @e[type=marker,tag=bw.rgen] at @s run fill ~-1 ~ ~-1 ~1 ~2 ~1 air replace #bw:placeable
execute as @e[type=marker,tag=bw.spawn] at @s run fill ~ ~ ~ ~ ~1 ~ air replace #bw:placeable
# teams
scoreboard players set @e[type=marker,tag=bw.base] bw.alive 0
execute as @a[tag=bw.in,scores={bw.state=1..2}] run function bw:base/count
execute as @e[type=marker,tag=bw.base,scores={bw.dead=0}] at @s run function bw:base/second
execute as @e[tag=bw.pet] at @s run function bw:fx/pet_second
function bw:side/update
function bw:game/check
