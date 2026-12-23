scoreboard players add @a wl.hold 0
scoreboard players add @a wl.aim 0
scoreboard players add @a wl.on 0
scoreboard players remove @a[scores={wl.cd=1..}] wl.cd 1
scoreboard players remove @a[scores={wl.hold=1..}] wl.hold 1
execute as @a at @s if items entity @s weapon.offhand *[minecraft:custom_data~{gun:{}}] run function wl:gun/f_key
execute as @a at @s if items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run function wl:gun/held
execute as @a[scores={wl.on=1}] unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run function wl:gun/put_away
