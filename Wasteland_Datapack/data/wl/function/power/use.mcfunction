execute if entity @s[tag=wl.belt] if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"cable"}] run return run title @a[tag=wl.who] actionbar {"text": "It needs no power", "color": "yellow"}
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"cable"}] run return run function wl:power/cable
execute if entity @s[tag=wl.d_turret] run return 0
# a Repair Kit can be sorted too, when there is nothing to repair
execute if entity @s[tag=wl.d_sorter] if score @s wl.hp matches 60.. run return run function wl:sort/tap
execute if entity @s[tag=wl.d_sorter_pro] if score @s wl.hp matches 60.. run return run function wl:sort/tap
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"repair_kit"}] run return run function wl:power/repair
execute if entity @s[tag=wl.sorts] run return run function wl:sort/tap
execute if entity @s[tag=wl.d_unloader] run return run function wl:sort/turn
execute if entity @s[tag=wl.d_pole] if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"zip_line"}] run return run function wl:zip/tap
execute if entity @s[tag=wl.d_pole] if entity @e[type=minecraft:marker,tag=wl.ze,distance=..0.4] unless items entity @a[tag=wl.who,limit=1] weapon.mainhand * run return run function wl:zip/ride
execute if entity @s[tag=wl.d_pole] if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:bat_spawn_egg[minecraft:custom_data~{wl:"pole"}] run return run function wl:power/stack_pole
execute if entity @s[tag=wl.d_fence] if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:bat_spawn_egg[minecraft:custom_data~{wl:"fence"}] run return run function wl:power/stack_fence
execute if entity @s[tag=wl.d_gate] if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:bat_spawn_egg[minecraft:custom_data~{wl:"gate"}] run return run function wl:power/stack_gate
execute if entity @s[tag=wl.d_gate,tag=!wl.on] run return run function wl:power/by_hand
execute if entity @s[tag=wl.d_elevator] if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:bat_spawn_egg[minecraft:custom_data~{wl:"elevator"}] run return run function wl:power/stack_elevator
execute if entity @s[tag=wl.d_elevator] run return run function wl:belt/flip
execute if entity @s[tag=wl.d_conveyor] if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:bat_spawn_egg[minecraft:custom_data~{wl:"conveyor"}] run return run function wl:belt/extend
execute if entity @s[tag=wl.d_conveyor] run return run function wl:belt/turn
execute if entity @s[tag=wl.d_gas_pump] if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"empty_can"}] run return run function wl:power/draw_can
execute if entity @s[tag=wl.d_oil_pump] unless score @s wl.mode matches 1 run return run function wl:oil/fix
execute if entity @s[tag=wl.d_oil_pump] if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"empty_can"}] run return run function wl:oil/draw
execute if entity @s[tag=wl.d_chem] run function wl:power/solve_now
execute if entity @s[tag=wl.d_chem,tag=wl.on] run return run execute as @a[tag=wl.who,limit=1] at @s run function wl:power/open_chem
execute if entity @s[tag=wl.d_monitor] run function wl:power/solve_now
execute if entity @s[tag=wl.d_monitor,tag=wl.on] run return run function wl:cam/open
execute if entity @s[tag=wl.d_keypad] run return run function wl:bunker/ask
execute if entity @s[tag=wl.d_altar] run return run execute as @a[tag=wl.who,limit=1] at @s run function wl:boss/open
execute if entity @s[tag=wl.d_grid,tag=!wl.on] run return run function wl:grid/fix
execute if entity @s[tag=wl.d_radio] run return run function wl:bunker/radio
execute if entity @s[tag=wl.d_reactor] run function wl:reactor/tap
execute if entity @s[tag=wl.d_reactor] if score #fed wl.v matches 1 run return 0
execute if entity @s[tag=wl.d_crusher] run function wl:power/feed
execute if entity @s[tag=wl.d_crusher] if score #fed wl.v matches 1 run return 0
execute if entity @s[tag=wl.d_refinery] run function wl:power/feed_oil
execute if entity @s[tag=wl.d_refinery] if score #fed wl.v matches 1 run return 0
execute if entity @s[tag=wl.d_lift] if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"fuel_can"}] run function wl:power/fill
execute if entity @s[tag=wl.d_fusebox] run function wl:power/order
execute if entity @s[tag=wl.d_generator] run function wl:power/generator
execute if entity @s[tag=wl.d_switch] run function wl:power/toggle
scoreboard players set #dirty wl.v 1
scoreboard players set #real wl.v 0
function wl:power/solve
function wl:power/tell
