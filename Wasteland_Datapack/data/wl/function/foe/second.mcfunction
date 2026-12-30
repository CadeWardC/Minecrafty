execute as @e[type=minecraft:marker,tag=wl.camp] at @s if entity @a[distance=..60] run function wl:camp/second
execute as @e[type=minecraft:marker,tag=wl.tower] at @s if entity @a[distance=..60] run function wl:tower/second
execute as @e[type=minecraft:item_display,tag=wl.head,tag=wl.posthead] at @s unless entity @e[type=minecraft:skeleton,tag=wl.gunpost,distance=..2.2] run function wl:gunpost/gone
execute as @a unless score @s wl.hearts matches 0.. run scoreboard players set @s wl.hearts 0
execute as @a[scores={wl.hearts=1..}] run function wl:boss/keep
execute unless entity @e[type=minecraft:zombie,tag=wl.boss,scores={wl.bar=0}] run bossbar set wl:b0 visible false
execute unless entity @e[type=minecraft:zombie,tag=wl.boss,scores={wl.bar=1}] run bossbar set wl:b1 visible false
execute unless entity @e[type=minecraft:zombie,tag=wl.boss,scores={wl.bar=2}] run bossbar set wl:b2 visible false
execute unless entity @e[type=minecraft:zombie,tag=wl.boss,scores={wl.bar=3}] run bossbar set wl:b3 visible false
