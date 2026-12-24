scoreboard players operation #cid wl.v = @s wl.id
playsound minecraft:entity.zombie.attack_wooden_door hostile @a ~ ~ ~ .3 1.6
execute as @e[type=minecraft:marker,tag=wl.main] if score @s wl.id = #cid wl.v run function wl:power/bitten
