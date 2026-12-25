tag @s add wl.bird
tag @s add wl.beast
data merge entity @s {"size": 0, "DeathLootTable": "wl:entities/bird", "CustomName": {"text": "Zombie Bird"}, "equipment": {"head": {"id": "minecraft:stone_button", "count": 1}}, "drop_chances": {"head": 0.0}}
effect give @s minecraft:invisibility infinite 0 true
attribute @s minecraft:max_health base set 6
attribute @s minecraft:attack_damage base set 6
attribute @s minecraft:attack_damage modifier add wl:beast -4 add_value
data modify entity @s Health set value 6f
summon minecraft:item_display ~ ~ ~ {Tags:["wl.birdlook","wl.new"],teleport_duration:2,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:zombie_bird"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,-.1f,0f],scale:[1.25f,1.25f,1.25f]}}
ride @e[type=minecraft:item_display,tag=wl.new,distance=..2,limit=1] mount @s
tag @e[type=minecraft:item_display,tag=wl.new,distance=..2] remove wl.new
