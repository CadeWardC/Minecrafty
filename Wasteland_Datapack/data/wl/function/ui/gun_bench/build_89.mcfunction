execute store result score #n_barrel wl.v if items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"rifled_barrel"}]
execute unless score #n_barrel wl.v matches 2.. run return 0
execute store result score #n_bolt wl.v if items block ~ ~ ~ container.2 *[minecraft:custom_data~{wl:"bolt"}]
execute unless score #n_bolt wl.v matches 1.. run return 0
execute store result score #n_receiver wl.v if items block ~ ~ ~ container.11 *[minecraft:custom_data~{wl:"receiver"}]
execute unless score #n_receiver wl.v matches 1.. run return 0
execute store result score #n_magazine wl.v if items block ~ ~ ~ container.20 *[minecraft:custom_data~{wl:"magazine"}]
execute unless score #n_magazine wl.v matches 1.. run return 0
execute store result score #n_trigger wl.v if items block ~ ~ ~ container.22 *[minecraft:custom_data~{wl:"trigger"}]
execute unless score #n_trigger wl.v matches 1.. run return 0
execute store result score #n_stock wl.v if items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"stock"}]
execute unless score #n_stock wl.v matches 1.. run return 0
execute store result score #n_extra wl.v if items block ~ ~ ~ container.4 *[minecraft:custom_data~{wl:"steel"}]
execute unless score #n_extra wl.v matches 2.. run return 0
execute as @a[tag=wl.took,limit=1] run function wl:ui/gun_bench/give_89
execute if score #lucky wl.v matches 1 run return 0
scoreboard players set @s wl.want -1
scoreboard players remove #n_barrel wl.v 2
scoreboard players operation #n wl.v = #n_barrel wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.9 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:9}
scoreboard players remove #n_bolt wl.v 1
scoreboard players operation #n wl.v = #n_bolt wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.2 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:2}
scoreboard players remove #n_receiver wl.v 1
scoreboard players operation #n wl.v = #n_receiver wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.11 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:11}
scoreboard players remove #n_magazine wl.v 1
scoreboard players operation #n wl.v = #n_magazine wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.20 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:20}
scoreboard players remove #n_trigger wl.v 1
scoreboard players operation #n wl.v = #n_trigger wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.22 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:22}
scoreboard players remove #n_stock wl.v 1
scoreboard players operation #n wl.v = #n_stock wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.14 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:14}
scoreboard players remove #n_extra wl.v 2
scoreboard players operation #n wl.v = #n_extra wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.4 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:4}
