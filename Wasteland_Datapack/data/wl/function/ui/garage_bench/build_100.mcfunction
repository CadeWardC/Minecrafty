execute store result score #n_body wl.v if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"steel"}]
execute unless score #n_body wl.v matches 6.. run return 0
execute store result score #n_extra wl.v if items block ~ ~ ~ container.5 *[minecraft:custom_data~{wl:"turret"}]
execute unless score #n_extra wl.v matches 1.. run return 0
execute store result score #n_extra2 wl.v if items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"circuit"}]
execute unless score #n_extra2 wl.v matches 1.. run return 0
execute as @a[tag=wl.took,limit=1] run function wl:ui/garage_bench/give_100
execute if score #lucky wl.v matches 1 run return 0
scoreboard players set @s wl.want -1
scoreboard players remove #n_body wl.v 6
scoreboard players operation #n wl.v = #n_body wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.3 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:3}
scoreboard players remove #n_extra wl.v 1
scoreboard players operation #n wl.v = #n_extra wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.5 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:5}
scoreboard players remove #n_extra2 wl.v 1
scoreboard players operation #n wl.v = #n_extra2 wl.v
execute if score #n wl.v matches ..0 run item replace block ~ ~ ~ container.23 with minecraft:air
execute if score #n wl.v matches 1.. run function wl:ui/count {c:23}
