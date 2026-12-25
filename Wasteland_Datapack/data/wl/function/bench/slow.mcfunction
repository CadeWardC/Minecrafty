# every second: nothing that only belongs on a screen may stay with anyone, and parts from before 0.9 are swapped for ones a crafting table can tell apart
scoreboard players set #bench wl.v 0
clear @a *[minecraft:custom_data~{ui:1b}]
execute at @e[type=interaction,tag=wl.b_workbench] as @a[distance=..8] if items entity @s container.* minecraft:music_disc_5 run function wl:bench/renew
