tag @s add wl.armed
scoreboard players set @s wl.age 120
tp @s ~ ~ ~ ~ 0
summon minecraft:bat ~ ~ ~ {Tags:["wl.lure"],NoAI:1b,NoGravity:1b,Silent:1b,PersistenceRequired:1b,Health:20f,DeathLootTable:"minecraft:empty",active_effects:[{id:"minecraft:invisibility",amplifier:0b,duration:-1,show_particles:0b},{id:"minecraft:resistance",amplifier:127b,duration:-1,show_particles:0b}]}
