execute unless block ~ ~ ~ minecraft:barrel run return run kill @s
# nobody has looked inside yet
execute if data block ~ ~ ~ LootTable run return 0
execute unless data entity @s data.at run return run execute store result entity @s data.at int 1 run scoreboard players get #now wl.v
execute store result score #at wl.v run data get entity @s data.at
scoreboard players operation #age wl.v = #now wl.v
scoreboard players operation #age wl.v -= #at wl.v
execute if entity @s[tag=wl.normal] if score #age wl.v matches ..71999 run return 0
execute if entity @s[tag=wl.oil] if score #age wl.v matches ..23999 run return 0
execute if entity @a[distance=..24] run return 0
data remove entity @s data.at
execute store result score #n wl.v run data get block ~ ~ ~ Items
# a loot table in the container would wipe what somebody left inside, so then the new things are added
execute if score #n wl.v matches 0 run return run data modify block ~ ~ ~ LootTable set from entity @s data.table
execute if score #n wl.v < #14 wl.v run function wl:world/add with entity @s data
