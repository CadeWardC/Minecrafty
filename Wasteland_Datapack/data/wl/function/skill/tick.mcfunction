execute as @a unless score @s wl.mechanics matches 0.. run function wl:skill/reset
scoreboard players enable @a wl.skills
execute as @a[scores={wl.skills=1..}] run function wl:skill/open
execute as @a[scores={wl.k_zombie=1..}] at @s run function wl:skill/kill_zombie
execute as @a[scores={wl.k_husk=1..}] at @s run function wl:skill/kill_husk
execute as @a[scores={wl.k_zombie_villager=1..}] at @s run function wl:skill/kill_zombie_villager
execute as @a[scores={wl.k_drowned=1..}] at @s run function wl:skill/kill_drowned
execute as @a[scores={wl.show=1..}] run function wl:skill/fade
scoreboard players add @a wl.lived 1
# @e skips the dead, so this waits for the respawn
execute as @e[type=minecraft:player,scores={wl.died=1..}] at @s run function wl:skill/new_person
