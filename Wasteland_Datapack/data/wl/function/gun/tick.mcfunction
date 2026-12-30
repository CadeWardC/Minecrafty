scoreboard players add @a wl.hold 0
scoreboard players add @a wl.aim 0
scoreboard players add @a wl.on 0
scoreboard players add @a wl.up 0
scoreboard players add @a wl.eye 0
scoreboard players add @a wl.auto 0
scoreboard players add @a wl.rf 0
scoreboard players add @a wl.back 0
scoreboard players add @a wl.q 0
scoreboard players remove @a[scores={wl.cd=1..}] wl.cd 1
scoreboard players remove @a[scores={wl.hold=1..}] wl.hold 1
scoreboard players remove @a[scores={wl.loud=1..}] wl.loud 1
scoreboard players remove @a[scores={wl.th=1..}] wl.th 1
scoreboard players remove @a[scores={wl.tap=1..}] wl.tap 1
scoreboard players remove @a[scores={wl.shot=1..}] wl.shot 1
execute as @a[scores={wl.gl=1..}] at @s run function wl:gun/next_grenade
execute as @a unless score @s wl.pid matches 1.. run function wl:gun/number
scoreboard players add #even wl.v 1
execute if score #even wl.v matches 2.. run scoreboard players set #even wl.v 0
execute if score #even wl.v matches 0 as @e[type=minecraft:marker,tag=wl.glow] at @s run function wl:gun/glow_age
execute as @a at @s if items entity @s weapon.offhand *[minecraft:custom_data~{gun:{}}] run function wl:gun/f_key
execute as @a at @s if items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run function wl:gun/held
execute as @a[scores={wl.on=1}] unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run function wl:gun/put_away
