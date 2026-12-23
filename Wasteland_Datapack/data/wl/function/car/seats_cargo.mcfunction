scoreboard players set #miss wl.v 0
execute unless entity @e[tag=wl.me,tag=wl.seat0,distance=..12] run scoreboard players set #miss wl.v 1
execute unless entity @e[tag=wl.me,tag=wl.seat1,distance=..12] run scoreboard players set #miss wl.v 1
execute unless entity @e[tag=wl.me,tag=wl.seat2,distance=..12] run scoreboard players set #miss wl.v 1
execute unless entity @e[tag=wl.me,tag=wl.seat3,distance=..12] run scoreboard players set #miss wl.v 1
execute unless entity @e[tag=wl.me,tag=wl.seat4,distance=..12] run scoreboard players set #miss wl.v 1
execute unless entity @e[tag=wl.me,tag=wl.seat5,distance=..12] run scoreboard players set #miss wl.v 1
execute if score #miss wl.v matches 0 run return run scoreboard players set @s wl.age 0
scoreboard players add @s wl.age 1
execute if score @s wl.age matches ..3 run return 0
execute unless entity @e[tag=wl.me,tag=wl.seat0,distance=..12] run summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.seat","wl.seat0"],teleport_duration:2}
execute unless entity @e[tag=wl.me,tag=wl.seat1,distance=..12] run summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.seat","wl.seat1"],teleport_duration:2}
execute unless entity @e[tag=wl.me,tag=wl.seat2,distance=..12] run summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.seat","wl.seat2"],teleport_duration:2}
execute unless entity @e[tag=wl.me,tag=wl.seat3,distance=..12] run summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.seat","wl.seat3"],teleport_duration:2}
execute unless entity @e[tag=wl.me,tag=wl.seat4,distance=..12] run summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.seat","wl.seat4"],teleport_duration:2}
execute unless entity @e[tag=wl.me,tag=wl.seat5,distance=..12] run summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.seat","wl.seat5"],teleport_duration:2}
scoreboard players operation @e[tag=wl.new,distance=..3] wl.id = #id wl.v
team join wl.car @e[tag=wl.new,distance=..3]
tag @e[tag=wl.new,distance=..3] add wl.me
tag @e[tag=wl.new,distance=..3] remove wl.new
tag @s add wl.awake
