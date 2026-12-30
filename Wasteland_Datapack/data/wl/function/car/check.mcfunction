# only the electric ones are found broken. Before 0.9.1 armored trucks were too, and nothing could repair them
tag @s[tag=wl.broken,tag=!wl.ev] remove wl.broken
scoreboard players operation #id wl.v = @s wl.id
function wl:car/mine
# the click box is only there while someone stands outside, so riders can shoot past it
scoreboard players set #out wl.v 0
execute if entity @a[distance=..8,tag=!wl.ride] run scoreboard players set #out wl.v 1
execute if score #out wl.v matches 0 as @e[tag=wl.me,tag=wl.carbox,distance=..12] unless data entity @s {height:0f} run data merge entity @s {width:0f,height:0f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_bike] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:1.5f,height:1.7f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_buggy] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:2.1f,height:2.0f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_muscle] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:2.3f,height:1.9f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_truck] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:2.3f,height:2.3f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_van] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:2.4f,height:2.7f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_armored] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:2.6f,height:2.8f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_miner] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:2.2f,height:2.3f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_ebike] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:1.5f,height:1.7f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_ecar] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:2.3f,height:2.1f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_heli] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:2.4f,height:2.6f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_chopper] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:2.8f,height:3f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_plane] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:2.2f,height:2.3f}
execute if score #out wl.v matches 1 if entity @s[tag=wl.t_cargo] as @e[tag=wl.me,tag=wl.carbox,distance=..12] if data entity @s {height:0f} run data merge entity @s {width:3f,height:3.2f}
execute unless entity @e[tag=wl.me,tag=wl.body,distance=..0.1] run tag @s add wl.awake
# zombies pull a car with people in it apart, unless it is on the move
scoreboard players set #in wl.v 0
execute as @e[tag=wl.me,tag=wl.seat,distance=..12] on passengers run scoreboard players add #in wl.v 1
execute if score #in wl.v matches 1.. run effect give @a[tag=wl.ride,distance=..4] minecraft:resistance 2 1 true
execute if score #in wl.v matches 1.. if score @s wl.spd matches -199..199 if score @s wl.hp matches 1.. run function wl:car/mobbed
execute if entity @s[tag=wl.u_roof_gun] run function wl:car/gun
execute if score @s wl.hp matches ..0 unless entity @s[tag=wl.dead] run function wl:car/break
execute if score @s wl.hp matches 1.. run tag @s remove wl.dead
execute if score @s wl.hp matches 1.. run tag @s remove wl.boomed
execute if entity @s[tag=wl.broken] run particle minecraft:smoke ~ ~1 ~ .4 .2 .4 .01 3
execute if score @s wl.hp matches ..0 run particle minecraft:campfire_cosy_smoke ~ ~1.2 ~ .3 .1 .3 .01 1
execute if entity @s[tag=wl.t_bike] run function wl:car/seats_bike
execute if entity @s[tag=wl.t_buggy] run function wl:car/seats_buggy
execute if entity @s[tag=wl.t_muscle] run function wl:car/seats_muscle
execute if entity @s[tag=wl.t_truck] run function wl:car/seats_truck
execute if entity @s[tag=wl.t_van] run function wl:car/seats_van
execute if entity @s[tag=wl.t_armored] run function wl:car/seats_armored
execute if entity @s[tag=wl.t_miner] run function wl:car/seats_miner
execute if entity @s[tag=wl.t_ebike] run function wl:car/seats_ebike
execute if entity @s[tag=wl.t_ecar] run function wl:car/seats_ecar
execute if entity @s[tag=wl.t_heli] run function wl:car/seats_heli
execute if entity @s[tag=wl.t_chopper] run function wl:car/seats_chopper
execute if entity @s[tag=wl.t_plane] run function wl:car/seats_plane
execute if entity @s[tag=wl.t_cargo] run function wl:car/seats_cargo
tag @e[tag=wl.me,distance=..12] remove wl.me
