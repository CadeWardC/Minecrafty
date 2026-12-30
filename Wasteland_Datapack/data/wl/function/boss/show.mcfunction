execute if score @s wl.bar matches 0 store result bossbar wl:b0 value run data get entity @s Health
execute if score @s wl.bar matches 0 run bossbar set wl:b0 players @a[distance=..70]
execute if score @s wl.bar matches 1 store result bossbar wl:b1 value run data get entity @s Health
execute if score @s wl.bar matches 1 run bossbar set wl:b1 players @a[distance=..70]
execute if score @s wl.bar matches 2 store result bossbar wl:b2 value run data get entity @s Health
execute if score @s wl.bar matches 2 run bossbar set wl:b2 players @a[distance=..70]
execute if score @s wl.bar matches 3 store result bossbar wl:b3 value run data get entity @s Health
execute if score @s wl.bar matches 3 run bossbar set wl:b3 players @a[distance=..70]
