execute store result score #diff wl.v run difficulty
scoreboard players enable @a wl.drop
execute as @a[scores={wl.drop=1..}] at @s run function wl:drop/where
execute if score #drop wl.v matches 1.. run function wl:drop/second
execute if score #hunter wl.v matches 1.. run function wl:hunter/second
# left over from something that ended while this place wasn't loaded
execute unless score #drop wl.v matches 2 run kill @e[type=minecraft:item_display,tag=wl.crate]
execute if score #drop wl.v matches 0..1 run kill @e[type=minecraft:item_display,tag=wl.crashed]
execute if score #drop wl.v matches 0 as @e[type=minecraft:zombie,tag=wl.dguard] run function wl:drop/stray
# nobody came for it: the raiders took what was in it
execute if score #drop wl.v matches 0 at @e[type=minecraft:marker,tag=wl.drop] if data block ~ ~ ~ LootTable run function wl:drop/missed
execute if score #drop wl.v matches 0 run kill @e[type=minecraft:marker,tag=wl.drop]
execute if score #drop wl.v matches 0 as @e[type=minecraft:skeleton,tag=wl.raider,tag=!wl.foe] run data merge entity @s {PersistenceRequired:0b}
execute if score #hunter wl.v matches 0 as @e[type=minecraft:item_display,tag=wl.hdisp] at @s run function wl:hunter/gone
execute if score #diff wl.v matches 0 run return 0
execute unless entity @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,predicate=wl:overworld] run return 0
scoreboard players remove #drop_t wl.v 1
execute if score #drop_t wl.v matches ..0 run function wl:drop/due
# it leaves newcomers alone: only those who have been alive for a day are worth the fuel
execute unless entity @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe,predicate=wl:overworld,scores={wl.lived=24000..}] run return 0
scoreboard players remove #hunt_t wl.v 1
execute if score #hunt_t wl.v matches ..0 run function wl:hunter/due
