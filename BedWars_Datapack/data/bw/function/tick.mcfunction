execute as @a unless score @s bw.id matches 1.. run function bw:player/init
execute as @a[scores={bw.leave=1..}] run function bw:player/rejoin
scoreboard players enable @a bw.menu
scoreboard players enable @a bw.lobby
# /trigger bw.lobby does the same as the menu's Join lobby button
scoreboard players set @a[scores={bw.lobby=1..}] bw.menu 2
scoreboard players set @a[scores={bw.lobby=1..}] bw.lobby 0
execute as @a unless score @s bw.menu matches 0 run function bw:menu/handle
execute as @e[type=interaction,tag=bw.npc] if data entity @s interaction run function bw:npc/click
execute if score #state bw.v matches 3..4 run function bw:tick_game
execute as @a[tag=bw.in,scores={bw.state=0}] at @s if entity @s[y=-64,dy=144] run function bw:player/to_lobby
scoreboard players add #t bw.v 1
execute if score #t bw.v matches 20.. run function bw:second
