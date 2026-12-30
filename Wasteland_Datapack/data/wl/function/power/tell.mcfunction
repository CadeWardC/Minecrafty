scoreboard players operation #net wl.v = @s wl.net
tag @e[type=minecraft:item_display,tag=wl.sum] remove wl.sum
function wl:power/count
scoreboard players operation #min wl.v = @s wl.tank
scoreboard players add #min wl.v 59
scoreboard players operation #min wl.v /= #60 wl.v
scoreboard players operation #full wl.v = #store wl.v
execute if score #banks wl.v matches 1.. run scoreboard players operation #full wl.v /= #banks wl.v
# rounded up: 0% is really empty
scoreboard players set #k wl.v 120
scoreboard players add #full wl.v 119
scoreboard players operation #full wl.v /= #k wl.v
scoreboard players set #dark wl.v 0
execute if score #make wl.v < #use wl.v run scoreboard players set #dark wl.v 1
execute if score #dark wl.v matches 1 if score #store wl.v matches 1.. if score #dry wl.v matches 0 run scoreboard players set #dark wl.v 0
execute if entity @s[tag=wl.d_generator,tag=wl.on] run return run function wl:power/tell_run
execute if entity @s[tag=wl.d_generator] if score @s wl.tank matches 1.. run return run function wl:power/tell_idle
execute if entity @s[tag=wl.d_generator] run return run function wl:power/tell_empty
execute if entity @s[tag=wl.d_switch,tag=wl.on] run return run function wl:power/tell_closed
execute if entity @s[tag=wl.d_switch] run return run function wl:power/tell_open
execute if entity @s[tag=wl.d_fusebox] if score @s wl.mode matches 0 run return run function wl:power/tell_box_0
execute if entity @s[tag=wl.d_fusebox] if score @s wl.mode matches 1 run return run function wl:power/tell_box_1
execute if entity @s[tag=wl.d_fusebox] if score @s wl.mode matches 2 run return run function wl:power/tell_box_2
execute if entity @s[tag=wl.d_tripwire,tag=wl.on] run return run function wl:power/tell_seen
execute if entity @s[tag=wl.d_tripwire] run return run function wl:power/tell_quiet
execute if entity @s[tag=wl.d_motion,tag=wl.on] run return run function wl:power/tell_seen
execute if entity @s[tag=wl.d_motion] run return run function wl:power/tell_quiet
execute if entity @s[tag=wl.d_reactor,tag=wl.on] run return run function wl:power/tell_run
execute if entity @s[tag=wl.d_reactor] if score @s wl.tank matches 1.. run return run function wl:power/tell_idle
execute if entity @s[tag=wl.d_reactor] run return run function wl:power/tell_no_rod
execute if entity @s[tag=wl.d_treadmill,tag=wl.on] run return run function wl:power/tell_tread_on
execute if entity @s[tag=wl.d_treadmill] run return run function wl:power/tell_tread_off
execute if entity @s[tag=wl.d_lift] run function wl:power/cans_left
execute if entity @s[tag=wl.d_lift] run return run function wl:power/tell_lift
execute if entity @s[tag=wl.d_gas_pump] run function wl:power/cans_whole
execute if entity @s[tag=wl.d_gas_pump] run return run function wl:power/tell_pump
execute if entity @s[tag=wl.d_oil_pump] run function wl:power/cans_whole
execute if entity @s[tag=wl.d_oil_pump] run return run function wl:power/tell_oil
execute if entity @s[tag=wl.d_charger] run function wl:power/battery
execute if entity @s[tag=wl.d_charger] if score #min wl.v matches 0.. run return run function wl:power/tell_charging
execute if entity @s[tag=wl.d_charger] run return run function wl:power/tell_no_car
execute if entity @s[tag=wl.d_crusher] run scoreboard players operation #min wl.v = @s wl.many
execute if entity @s[tag=wl.d_crusher] unless score @s wl.many matches 1.. run return run function wl:power/tell_crush_empty
execute if entity @s[tag=wl.d_crusher] if score @s wl.job matches 0 run return run function wl:power/tell_crush_0
execute if entity @s[tag=wl.d_crusher] if score @s wl.job matches 1 run return run function wl:power/tell_crush_1
execute if entity @s[tag=wl.d_crusher] if score @s wl.job matches 2 run return run function wl:power/tell_crush_2
execute if entity @s[tag=wl.d_crusher] if score @s wl.job matches 3 run return run function wl:power/tell_crush_3
execute if entity @s[tag=wl.d_crusher] if score @s wl.job matches 4 run return run function wl:power/tell_crush_4
execute if entity @s[tag=wl.d_crusher] if score @s wl.job matches 5 run return run function wl:power/tell_crush_5
execute if entity @s[tag=wl.d_refinery] run scoreboard players operation #min wl.v = @s wl.many
execute if entity @s[tag=wl.d_refinery] unless score @s wl.many matches 1.. run return run function wl:power/tell_oil_empty
execute if entity @s[tag=wl.d_refinery] if score @s wl.job matches 6 run return run function wl:power/tell_crush_6
execute if entity @s[tag=wl.d_refinery] if score @s wl.job matches 7 run return run function wl:power/tell_crush_7
function wl:power/tell_none
