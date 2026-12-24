execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"cable"}] run return run function wl:power/cable
execute if entity @s[tag=wl.d_turret] run return 0
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_5[minecraft:custom_data~{wl:"repair_kit"}] run return run function wl:power/repair
execute if entity @s[tag=wl.d_pole] if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:bat_spawn_egg[minecraft:custom_data~{wl:"pole"}] run return run function wl:power/stack_pole
execute if entity @s[tag=wl.d_fence] if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:bat_spawn_egg[minecraft:custom_data~{wl:"fence"}] run return run function wl:power/stack_fence
execute if entity @s[tag=wl.d_generator] run function wl:power/generator
execute if entity @s[tag=wl.d_switch] run function wl:power/toggle
scoreboard players set #dirty wl.v 1
scoreboard players set #real wl.v 0
function wl:power/solve
function wl:power/tell
