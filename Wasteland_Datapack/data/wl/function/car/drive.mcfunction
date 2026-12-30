scoreboard players operation #id wl.v = @s wl.id
function wl:car/mine
# cars from before 0.2.3 don't have these yet
scoreboard players add @s wl.acc 0
scoreboard players add @s wl.rate 0
scoreboard players add @s wl.str 0
scoreboard players set #gas wl.v 0
scoreboard players set #turn wl.v 0
scoreboard players set #driver wl.v 0
scoreboard players set #climb wl.v 0
scoreboard players set #lookp wl.v 0
scoreboard players set #nitro wl.v 0
execute as @e[tag=wl.me,tag=wl.seat0,distance=..12,limit=1] on passengers if entity @s[type=minecraft:player] run function wl:car/keys
execute unless score @s wl.hp matches 1.. run scoreboard players set #gas wl.v 0
execute unless score @s wl.fuel matches 1.. run scoreboard players set #gas wl.v 0
execute if entity @s[tag=wl.t_bike] run function wl:car/stats_bike
execute if entity @s[tag=wl.t_buggy] run function wl:car/stats_buggy
execute if entity @s[tag=wl.t_muscle] run function wl:car/stats_muscle
execute if entity @s[tag=wl.t_truck] run function wl:car/stats_truck
execute if entity @s[tag=wl.t_van] run function wl:car/stats_van
execute if entity @s[tag=wl.t_armored] run function wl:car/stats_armored
execute if entity @s[tag=wl.t_miner] run function wl:car/stats_miner
execute if entity @s[tag=wl.t_ebike] run function wl:car/stats_ebike
execute if entity @s[tag=wl.t_ecar] run function wl:car/stats_ecar
execute if entity @s[tag=wl.t_heli] run function wl:car/stats_heli
execute if entity @s[tag=wl.t_chopper] run function wl:car/stats_chopper
execute if entity @s[tag=wl.t_plane] run function wl:car/stats_plane
execute if entity @s[tag=wl.t_cargo] run function wl:car/stats_cargo
# the driver's skill
scoreboard players set #lv wl.v 0
execute as @a[tag=wl.driver,limit=1] run scoreboard players operation #lv wl.v = @s wl.driving
scoreboard players set #m wl.v 2
scoreboard players operation #m wl.v *= #lv wl.v
scoreboard players add #m wl.v 1000
scoreboard players operation #max wl.v *= #m wl.v
scoreboard players operation #max wl.v /= #1000 wl.v
execute if score @s wl.hp matches ..0 run scoreboard players set #max wl.v 0
execute if score @s wl.hp <= #weak wl.v run function wl:car/limp
execute if entity @s[tag=!wl.air] run function wl:car/land
execute if entity @s[tag=wl.air] run function wl:car/fly
execute if score @s wl.spd matches 200.. run function wl:car/ram_front
execute if score @s wl.spd matches ..-200 run function wl:car/ram_back
execute if score #driver wl.v matches 1 if score @s wl.hp matches 1.. if score @s wl.fuel matches 1.. run function wl:car/engine
execute if score #driver wl.v matches 1 run function wl:car/hud
function wl:car/sync
execute if score #driver wl.v matches 0 if score @s wl.spd matches 0 if entity @s[nbt={OnGround:1b}] run function wl:car/sleep
tag @a[tag=wl.driver] remove wl.driver
tag @e[tag=wl.me,distance=..12] remove wl.me
