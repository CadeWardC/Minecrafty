execute if entity @s[tag=wl.d_barricade_wood] unless block ~ ~ ~ minecraft:mangrove_roots run return run function wl:dev/mined_barricade_wood
execute if entity @s[tag=wl.d_barricade_steel] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_barricade_steel
execute if entity @s[tag=wl.d_spikes] unless block ~ ~ ~ minecraft:gray_carpet run return run function wl:dev/mined_spikes
execute if entity @s[tag=wl.d_wire] unless block ~ ~ ~ minecraft:gray_carpet run return run function wl:dev/mined_wire
execute if entity @s[tag=wl.d_mine] unless block ~ ~ ~ minecraft:gray_carpet run return run function wl:dev/mined_mine
execute if entity @s[tag=wl.d_turret] unless block ~ ~ ~ minecraft:barrel run return run function wl:dev/mined_turret
scoreboard players remove @s[scores={wl.pw=1..}] wl.pw 1
execute if score @s wl.pw matches 1.. run return 0
execute if entity @s[tag=wl.d_spikes] run function wl:dev/spikes
execute if entity @s[tag=wl.d_wire] run function wl:dev/wire
execute if entity @s[tag=wl.d_mine] run function wl:dev/mine
execute if entity @s[tag=wl.d_turret] run function wl:dev/turret
