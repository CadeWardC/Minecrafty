execute as @a unless score @s wl.digging matches 0.. run function wl:skill/fresh
scoreboard players enable @a wl.skills
execute as @a[scores={wl.dealt=1..}] at @s run function wl:skill/hit
execute if score #tick wl.v matches 7 run function wl:skill/second
# ore is paid at once, for the tool that dug it
execute as @a[scores={wl.d_coal_ore=1..}] run function wl:skill/dug_ore {b:coal_ore,k:coal}
execute as @a[scores={wl.d_deepslate_coal_ore=1..}] run function wl:skill/dug_ore {b:deepslate_coal_ore,k:coal}
execute as @a[scores={wl.d_copper_ore=1..}] run function wl:skill/dug_ore {b:copper_ore,k:copper}
execute as @a[scores={wl.d_deepslate_copper_ore=1..}] run function wl:skill/dug_ore {b:deepslate_copper_ore,k:copper}
execute as @a[scores={wl.d_iron_ore=1..}] run function wl:skill/dug_ore {b:iron_ore,k:iron}
execute as @a[scores={wl.d_deepslate_iron_ore=1..}] run function wl:skill/dug_ore {b:deepslate_iron_ore,k:iron}
execute as @a[scores={wl.d_lapis_ore=1..}] run function wl:skill/dug_ore {b:lapis_ore,k:lapis}
execute as @a[scores={wl.d_deepslate_lapis_ore=1..}] run function wl:skill/dug_ore {b:deepslate_lapis_ore,k:lapis}
execute as @a[scores={wl.d_gold_ore=1..}] run function wl:skill/dug_ore {b:gold_ore,k:gold}
execute as @a[scores={wl.d_deepslate_gold_ore=1..}] run function wl:skill/dug_ore {b:deepslate_gold_ore,k:gold}
execute as @a[scores={wl.d_redstone_ore=1..}] run function wl:skill/dug_ore {b:redstone_ore,k:redstone}
execute as @a[scores={wl.d_deepslate_redstone_ore=1..}] run function wl:skill/dug_ore {b:deepslate_redstone_ore,k:redstone}
execute as @a[scores={wl.d_diamond_ore=1..}] run function wl:skill/dug_ore {b:diamond_ore,k:diamond}
execute as @a[scores={wl.d_deepslate_diamond_ore=1..}] run function wl:skill/dug_ore {b:deepslate_diamond_ore,k:diamond}
execute as @a[scores={wl.d_deepslate_emerald_ore=1..}] run function wl:skill/dug_ore {b:deepslate_emerald_ore,k:titanium}
execute as @a[scores={wl.d_emerald_ore=1..}] run function wl:skill/dug_ore {b:emerald_ore,k:uranium}
execute as @a[scores={wl.skills=1..}] run function wl:skill/open
execute as @a[scores={wl.k_zombie=1..}] at @s run function wl:skill/kill_zombie
execute as @a[scores={wl.k_husk=1..}] at @s run function wl:skill/kill_husk
execute as @a[scores={wl.k_zombie_villager=1..}] at @s run function wl:skill/kill_zombie_villager
execute as @a[scores={wl.k_drowned=1..}] at @s run function wl:skill/kill_drowned
execute as @a[scores={wl.show=1..}] run function wl:skill/fade
scoreboard players add @a wl.lived 1
# @e skips the dead, so this waits for the respawn
execute as @e[type=minecraft:player,scores={wl.died=1..}] at @s run function wl:skill/died
