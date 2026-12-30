# run by dev/mined and dev/gone. Its cables and whole cans of fuel drop
execute positioned ~ ~-.51 ~ run kill @e[type=minecraft:interaction,tag=wl.tap,distance=..0.3]
execute unless entity @s[tag=wl.m] run return 0
execute as @e[type=minecraft:marker,tag=wl.end,distance=..0.4] run function wl:power/lose
execute as @e[type=minecraft:marker,tag=wl.ze,distance=..0.4] run function wl:zip/lose
execute if score @s wl.tank matches 600.. if entity @s[tag=!wl.d_treadmill,tag=!wl.d_gas_pump,tag=!wl.d_oil_pump,tag=!wl.d_reactor] run function wl:power/cans
execute if entity @s[tag=wl.d_oil_pump] run function wl:oil/gone
execute if entity @s[tag=wl.d_reactor] run function wl:reactor/gone
execute if entity @s[tag=wl.sorts] run function wl:sort/gone
execute if entity @s[tag=wl.d_treadmill] run function wl:power/free
execute if score @s wl.many matches 1.. run function wl:power/spill
scoreboard players set #dirty wl.v 1
