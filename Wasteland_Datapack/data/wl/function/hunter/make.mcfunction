summon minecraft:item_display ~ ~ ~ {Tags:["wl.hdisp"],teleport_duration:2,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:hunter"}},item_display:"none",view_range:3f,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,1.4f,0f],scale:[2.8f,2.8f,2.8f]}}
summon minecraft:ravager ~ ~ ~ {Tags:["wl.hunter"],NoAI:1b,NoGravity:1b,Silent:1b,PersistenceRequired:1b,CustomName:"Hunter Helicopter",DeathLootTable:"minecraft:empty",attributes:[{id:"minecraft:max_health",base:240},{id:"minecraft:knockback_resistance",base:1}],Health:240f,active_effects:[{id:"minecraft:invisibility",duration:-1,show_particles:0b},{id:"minecraft:fire_resistance",duration:-1,show_particles:0b}]}
scoreboard players set #hunter wl.v 1
scoreboard players set #h_side wl.v 1
execute store result score #r wl.v run random value 0..1
execute if score #r wl.v matches 1 run scoreboard players set #h_side wl.v -1
scoreboard players set #h_left wl.v 240
scoreboard players set #h_seen wl.v 60
scoreboard players set #h_wait wl.v 60
scoreboard players set #h_shots wl.v 0
scoreboard players set #h_up wl.v 0
scoreboard players set #h_sound wl.v 0
scoreboard players set #h_smoke wl.v 0
scoreboard players set #h_lost wl.v 0
tellraw @a[distance=..140] [{"text": "A helicopter is hunting ", "color": "dark_red"},{selector:"@e[type=minecraft:player,tag=wl.hprey,limit=1]",color:"white"},{"text": ". Shoot it down or hide inside!", "color": "dark_red"}]
