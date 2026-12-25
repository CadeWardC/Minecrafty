execute store result score #n_blades wl.v if items block ~ ~ ~ container.9 *[minecraft:custom_data~{wl:"propeller"}]
execute unless score #n_blades wl.v matches 2.. run return 0
execute store result score #n_engine wl.v if items block ~ ~ ~ container.10 *[minecraft:custom_data~{wl:"engine"}]
execute unless score #n_engine wl.v matches 2.. run return 0
execute store result score #n_controls wl.v if items block ~ ~ ~ container.11 *[minecraft:custom_data~{wl:"control_panel"}]
execute unless score #n_controls wl.v matches 1.. run return 0
execute store result score #n_frame wl.v if items block ~ ~ ~ container.12 *[minecraft:custom_data~{wl:"chassis"}]
execute unless score #n_frame wl.v matches 3.. run return 0
execute store result score #n_wings wl.v if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"wing"}]
execute unless score #n_wings wl.v matches 4.. run return 0
execute store result score #n_gear wl.v if items block ~ ~ ~ container.21 *[minecraft:custom_data~{wl:"landing_gear"}]
execute unless score #n_gear wl.v matches 2.. run return 0
execute store result score #n_battery wl.v if items block ~ ~ ~ container.13 *[minecraft:custom_data~{wl:"battery"}]
execute unless score #n_battery wl.v matches 2.. run return 0
execute store result score #n_body wl.v if items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"steel"}]
execute unless score #n_body wl.v matches 6.. run return 0
execute store result score #n_extra wl.v if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"titanium"}]
execute unless score #n_extra wl.v matches 8.. run return 0
execute as @a[tag=wl.took,limit=1] run function wl:ui/air_bench/give_103
execute if score #lucky wl.v matches 1 run return 0
scoreboard players set @s wl.want -1
scoreboard players remove #n_blades wl.v 2
scoreboard players operation #n wl.v = #n_blades wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.9 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:9}
scoreboard players remove #n_engine wl.v 2
scoreboard players operation #n wl.v = #n_engine wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.10 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:10}
scoreboard players remove #n_controls wl.v 1
scoreboard players operation #n wl.v = #n_controls wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.11 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:11}
scoreboard players remove #n_frame wl.v 3
scoreboard players operation #n wl.v = #n_frame wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.12 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:12}
scoreboard players remove #n_wings wl.v 4
scoreboard players operation #n wl.v = #n_wings wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.3 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:3}
scoreboard players remove #n_gear wl.v 2
scoreboard players operation #n wl.v = #n_gear wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.21 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:21}
scoreboard players remove #n_battery wl.v 2
scoreboard players operation #n wl.v = #n_battery wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.13 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:13}
scoreboard players remove #n_body wl.v 6
scoreboard players operation #n wl.v = #n_body wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.5 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:5}
scoreboard players remove #n_extra wl.v 8
scoreboard players operation #n wl.v = #n_extra wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.23 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:23}
