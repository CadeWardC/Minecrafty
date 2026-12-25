# the gun was taken out: what was on it goes with it
scoreboard players set @s wl.made -1
execute if items block ~ ~ ~ container.3 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.3 with minecraft:air
execute if items block ~ ~ ~ container.10 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.10 with minecraft:air
execute if items block ~ ~ ~ container.20 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.20 with minecraft:air
execute if items block ~ ~ ~ container.21 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.21 with minecraft:air
execute if items block ~ ~ ~ container.22 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.22 with minecraft:air
execute if items block ~ ~ ~ container.14 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.14 with minecraft:air
clear @a[distance=..10] *[minecraft:custom_data~{ui:1b}]
