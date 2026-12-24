function wl:mob/unaware
execute if score #unaware wl.v matches 0 run return 0
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @a[tag=wl.shooter,limit=1] wl.stealth
scoreboard players add #m wl.v 1000
scoreboard players operation #d wl.v *= #m wl.v
scoreboard players operation #d wl.v /= #1000 wl.v
execute if score #sly_paid wl.v matches 1 run return 0
scoreboard players set #sly_paid wl.v 1
execute as @a[tag=wl.shooter,limit=1] run function wl:skill/ambushed
