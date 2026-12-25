scoreboard players set #took wl.v 0
tag @a remove wl.took
tag @a remove wl.cur
$execute as @a[distance=..10] if items entity @s player.cursor *[minecraft:custom_data~{uk:"$(uk)"}] run tag @s add wl.cur
tag @a[tag=wl.cur] add wl.took
$execute unless entity @a[tag=wl.took] as @a[distance=..10] if items entity @s container.* *[minecraft:custom_data~{uk:"$(uk)"}] run tag @s add wl.took
$execute unless entity @a[tag=wl.took] as @a[distance=..10] if items entity @s weapon.offhand *[minecraft:custom_data~{uk:"$(uk)"}] run tag @s add wl.took
$execute unless entity @a[tag=wl.took] as @e[type=item,distance=..10] if items entity @s contents *[minecraft:custom_data~{uk:"$(uk)"}] on origin if entity @s[type=player,distance=..10] run tag @s add wl.took
$execute unless entity @a[tag=wl.took] as @e[type=item,distance=..10] if items entity @s contents *[minecraft:custom_data~{uk:"$(uk)"}] run tag @p[distance=..10] add wl.took
$execute as @e[type=item,distance=..10] if items entity @s contents *[minecraft:custom_data~{uk:"$(uk)"}] run kill @s
$clear @a[distance=..10] *[minecraft:custom_data~{uk:"$(uk)"}]
execute if entity @a[tag=wl.took] run return run scoreboard players set #took wl.v 1
# a hopper took it
execute if items block ~ ~-1 ~ container.0 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~-1 ~ container.0 with minecraft:air
execute if items block ~ ~-1 ~ container.1 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~-1 ~ container.1 with minecraft:air
execute if items block ~ ~-1 ~ container.2 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~-1 ~ container.2 with minecraft:air
execute if items block ~ ~-1 ~ container.3 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~-1 ~ container.3 with minecraft:air
execute if items block ~ ~-1 ~ container.4 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~-1 ~ container.4 with minecraft:air
