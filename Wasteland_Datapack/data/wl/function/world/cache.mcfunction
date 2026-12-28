# rigs from before there were pumps: their barrels have this tag
execute if entity @s[tag=wl.oil] run function wl:oil/old_rig
execute if block ~ ~ ~ minecraft:barrel if data block ~ ~ ~ LootTable run return 0
kill @s
