execute as @a unless score @s wl.on_melee = @s wl.melee run function wl:skill/set_melee
execute as @a unless score @s wl.on_digging = @s wl.digging run function wl:skill/set_digging
scoreboard players add #two wl.v 1
execute if score #two wl.v matches 2.. as @a[gamemode=!creative,gamemode=!spectator,tag=!wl.safe] at @s run function wl:skill/sneak
execute if score #two wl.v matches 2.. run scoreboard players set #two wl.v 0
execute as @a[scores={wl.d_stone=1..}] run function wl:skill/dug_ground {b:stone}
execute as @a[scores={wl.d_deepslate=1..}] run function wl:skill/dug_ground {b:deepslate}
execute as @a[scores={wl.d_granite=1..}] run function wl:skill/dug_ground {b:granite}
execute as @a[scores={wl.d_diorite=1..}] run function wl:skill/dug_ground {b:diorite}
execute as @a[scores={wl.d_andesite=1..}] run function wl:skill/dug_ground {b:andesite}
execute as @a[scores={wl.d_tuff=1..}] run function wl:skill/dug_ground {b:tuff}
execute as @a[scores={wl.d_calcite=1..}] run function wl:skill/dug_ground {b:calcite}
execute as @a[scores={wl.d_dirt=1..}] run function wl:skill/dug_ground {b:dirt}
execute as @a[scores={wl.d_coarse_dirt=1..}] run function wl:skill/dug_ground {b:coarse_dirt}
execute as @a[scores={wl.d_grass_block=1..}] run function wl:skill/dug_ground {b:grass_block}
execute as @a[scores={wl.d_sand=1..}] run function wl:skill/dug_ground {b:sand}
execute as @a[scores={wl.d_red_sand=1..}] run function wl:skill/dug_ground {b:red_sand}
execute as @a[scores={wl.d_gravel=1..}] run function wl:skill/dug_ground {b:gravel}
execute as @a[scores={wl.d_clay=1..}] run function wl:skill/dug_ground {b:clay}
execute as @a[scores={wl.d_sandstone=1..}] run function wl:skill/dug_ground {b:sandstone}
execute as @a[scores={wl.d_red_sandstone=1..}] run function wl:skill/dug_ground {b:red_sandstone}
execute as @a[scores={wl.d_netherrack=1..}] run function wl:skill/dug_ground {b:netherrack}
