scoreboard players operation #pid wl.v = @s wl.pid
execute as @a if score @s wl.pid = #pid wl.v run tag @s add wl.shooter

playsound minecraft:block.glass.break player @a ~ ~ ~ 1.5 .8
playsound minecraft:item.firecharge.use player @a ~ ~ ~ 1.5 .7
summon minecraft:marker ~ ~ ~ {Tags:["wl.fire","wl.new"]}
scoreboard players set @e[type=minecraft:marker,tag=wl.new,distance=..1] wl.age 16
scoreboard players operation @e[type=minecraft:marker,tag=wl.new,distance=..1] wl.pid = #pid wl.v
tag @e[type=minecraft:marker,tag=wl.new,distance=..1] remove wl.new

scoreboard players set #noise wl.v 16
execute as @a[tag=wl.shooter,limit=1] at @s run function wl:gun/noise
tag @a[tag=wl.shooter] remove wl.shooter
kill @s
