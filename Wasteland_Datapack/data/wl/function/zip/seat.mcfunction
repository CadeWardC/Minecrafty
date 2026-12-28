execute unless block ~ ~ ~ #wl:bullet_pass run return run title @a[tag=wl.who] actionbar {"text": "No room under the line. Put it up higher, on a few poles", "color": "yellow"}
summon minecraft:item_display ~ ~ ~ {Tags:["wl.zseat","wl.new"],teleport_duration:2}
tp @e[type=minecraft:item_display,tag=wl.zseat,tag=wl.new,distance=..1] ~ ~ ~ ~ ~
scoreboard players set @e[type=minecraft:item_display,tag=wl.zseat,tag=wl.new] wl.age 0
scoreboard players operation @e[type=minecraft:item_display,tag=wl.zseat,tag=wl.new] wl.to = #from wl.v
ride @a[tag=wl.who,limit=1] mount @e[type=minecraft:item_display,tag=wl.zseat,tag=wl.new,limit=1]
tag @e[type=minecraft:item_display,tag=wl.zseat,tag=wl.new] remove wl.new
playsound minecraft:block.chain.place player @a ~ ~ ~ 1 1.4
