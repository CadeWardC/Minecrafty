scoreboard players set @s wl.stage 1
execute at @e[type=minecraft:marker,tag=wl.p_bandit,distance=..44] run function wl:spawn/bandit
execute at @e[type=minecraft:marker,tag=wl.p_swordsman,distance=..44] run function wl:spawn/swordsman
execute at @e[type=minecraft:marker,tag=wl.p_warlord,distance=..44] run function wl:spawn/warlord
execute at @e[type=minecraft:marker,tag=wl.p_gunpost,distance=..44] run function wl:spawn/gunpost
execute as @e[type=minecraft:skeleton,tag=wl.foe,tag=!wl.camper,distance=..44] at @s run function wl:camp/join
