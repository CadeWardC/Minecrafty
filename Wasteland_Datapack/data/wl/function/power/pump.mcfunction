scoreboard players set #pumped wl.v 60
scoreboard players operation #pumped wl.v < #gas wl.v
scoreboard players operation #t wl.v = #can wl.v
scoreboard players set #k wl.v 600
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players operation #t wl.v *= #pumped wl.v
scoreboard players operation @s wl.fuel += #t wl.v
execute if score @s wl.fuel > #tank wl.v run scoreboard players operation @s wl.fuel = #tank wl.v
playsound minecraft:item.bucket.empty block @a ~ ~ ~ .3 .7
