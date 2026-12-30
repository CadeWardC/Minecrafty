scoreboard players set @s wl.stage 3
execute store result score @s wl.left run time query gametime
scoreboard players add @s wl.left 72000
execute at @e[type=minecraft:marker,tag=wl.p_stash,distance=..44] run setblock ~ ~ ~ minecraft:barrel[facing=up]{LootTable:"wl:cache/bandit"}
execute at @e[type=minecraft:marker,tag=wl.p_stash,distance=..44] run particle minecraft:totem_of_undying ~ ~1.2 ~ .3 .5 .3 .1 30
playsound minecraft:ui.toast.challenge_complete master @a[distance=..60] ~ ~ ~ 60 1
title @a[distance=..60] times 10 60 20
title @a[distance=..60] subtitle {"text": "Their stash is in the big hall", "color": "gray"}
title @a[distance=..60] title {"text": "The camp is yours", "color": "gold"}
tellraw @a[distance=..60] [{"text": "They come back in 60 minutes, unless an Auto Turret of yours stands here.", "color": "gray"}]
scoreboard players set #xp wl.v 300
execute as @a[distance=..60,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] at @s run function wl:skill/gain_gunplay
