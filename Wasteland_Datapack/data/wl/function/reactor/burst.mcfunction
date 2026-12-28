summon minecraft:marker ~ ~ ~ {Tags:["wl.rad","wl.leak","wl.new"]}
scoreboard players set @e[type=minecraft:marker,tag=wl.new,distance=..1] wl.age 900
tag @e[type=minecraft:marker,tag=wl.new,distance=..1] remove wl.new
playsound minecraft:block.fire.extinguish block @a ~ ~ ~ 3 .5
tellraw @a[distance=..64] {"text": "A reactor broke! It leaks radiation for 15 minutes.", "color": "green"}
