particle minecraft:explosion_emitter ~ ~1 ~
playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 3 .9
tag @s add wl.self
execute as @a[distance=..2.8,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run damage @s 10 wl:blast
execute as @a[distance=2.8..4.5,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run damage @s 5 wl:blast
execute as @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.self,distance=..4] run damage @s 24 wl:blast
tag @s remove wl.self
execute as @e[type=minecraft:pig,tag=wl.car,distance=..4] run scoreboard players remove @s wl.hp 20
