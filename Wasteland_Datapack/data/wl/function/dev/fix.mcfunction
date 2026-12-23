execute if entity @s[tag=wl.d_barricade_wood] if score @s wl.hp matches ..59 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_barricade_wood] run scoreboard players set @s wl.hp 60
execute if entity @s[tag=wl.d_barricade_steel] if score @s wl.hp matches ..239 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_barricade_steel] run scoreboard players set @s wl.hp 240
execute if entity @s[tag=wl.d_turret] if score @s wl.hp matches ..99 run scoreboard players set #fixed wl.v 1
execute if entity @s[tag=wl.d_turret] run scoreboard players set @s wl.hp 100
function wl:dev/check
execute if score #fixed wl.v matches 1 run playsound minecraft:block.anvil.use block @a ~ ~ ~ .6 1.3
