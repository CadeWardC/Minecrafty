execute if entity @s[tag=wl.d_barricade_wood] if score @s wl.hp matches ..59 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_barricade_wood] run scoreboard players set @s wl.hp 60
execute if entity @s[tag=wl.d_barricade_steel] if score @s wl.hp matches ..239 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_barricade_steel] run scoreboard players set @s wl.hp 240
execute if entity @s[tag=wl.d_turret] if score @s wl.hp matches ..99 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_turret] run scoreboard players set @s wl.hp 100
execute if entity @s[tag=wl.d_generator] if score @s wl.hp matches ..79 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_generator] run scoreboard players set @s wl.hp 80
execute if entity @s[tag=wl.d_solar] if score @s wl.hp matches ..29 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_solar] run scoreboard players set @s wl.hp 30
execute if entity @s[tag=wl.d_bank] if score @s wl.hp matches ..79 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_bank] run scoreboard players set @s wl.hp 80
execute if entity @s[tag=wl.d_pole] if score @s wl.hp matches ..39 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_pole] run scoreboard players set @s wl.hp 40
execute if entity @s[tag=wl.d_switch] if score @s wl.hp matches ..59 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_switch] run scoreboard players set @s wl.hp 60
execute if entity @s[tag=wl.d_lamp] if score @s wl.hp matches ..19 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_lamp] run scoreboard players set @s wl.hp 20
execute if entity @s[tag=wl.d_spotlight] if score @s wl.hp matches ..39 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_spotlight] run scoreboard players set @s wl.hp 40
execute if entity @s[tag=wl.d_fence] if score @s wl.hp matches ..79 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_fence] run scoreboard players set @s wl.hp 80
function wl:dev/check
execute if score #fixed wl.v matches 1 run playsound minecraft:block.anvil.use block @a ~ ~ ~ .6 1.3
