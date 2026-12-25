kill @s
scoreboard players set #put wl.v 0
execute if entity @s[tag=wl.k_barricade_wood] run function wl:dev/put_barricade_wood
execute if entity @s[tag=wl.k_barricade_steel] run function wl:dev/put_barricade_steel
execute if entity @s[tag=wl.k_spikes] run function wl:dev/put_spikes
execute if entity @s[tag=wl.k_wire] run function wl:dev/put_wire
execute if entity @s[tag=wl.k_mine] run function wl:dev/put_mine
execute if entity @s[tag=wl.k_turret] run function wl:dev/put_turret
execute if entity @s[tag=wl.k_generator] run function wl:dev/put_generator
execute if entity @s[tag=wl.k_solar] run function wl:dev/put_solar
execute if entity @s[tag=wl.k_bank] run function wl:dev/put_bank
execute if entity @s[tag=wl.k_pole] run function wl:dev/put_pole
execute if entity @s[tag=wl.k_switch] run function wl:dev/put_switch
execute if entity @s[tag=wl.k_lamp] run function wl:dev/put_lamp
execute if entity @s[tag=wl.k_spotlight] run function wl:dev/put_spotlight
execute if entity @s[tag=wl.k_fence] run function wl:dev/put_fence
execute if entity @s[tag=wl.k_treadmill] run function wl:dev/put_treadmill
execute if entity @s[tag=wl.k_fusebox] run function wl:dev/put_fusebox
execute if entity @s[tag=wl.k_gate] run function wl:dev/put_gate
execute if entity @s[tag=wl.k_alarm] run function wl:dev/put_alarm
execute if entity @s[tag=wl.k_power_bench] run function wl:dev/put_power_bench
execute if entity @s[tag=wl.k_lift] run function wl:dev/put_lift
execute if entity @s[tag=wl.k_crusher] run function wl:dev/put_crusher
execute if entity @s[tag=wl.k_charger] run function wl:dev/put_charger
execute if entity @s[tag=wl.k_gas_pump] run function wl:dev/put_gas_pump
execute if entity @s[tag=wl.k_tripwire] run function wl:dev/put_tripwire
execute if entity @s[tag=wl.k_motion] run function wl:dev/put_motion
