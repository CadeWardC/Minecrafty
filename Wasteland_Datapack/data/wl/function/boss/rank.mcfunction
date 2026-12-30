scoreboard players set #100 wl.v 100
scoreboard players operation #rank wl.v = #summoned wl.v
scoreboard players set #k wl.v 6
scoreboard players operation #m wl.v = #rank wl.v
execute if score #m wl.v matches 6.. run scoreboard players set #m wl.v 5
scoreboard players operation #m wl.v *= #k wl.v
scoreboard players add #m wl.v 100
scoreboard players operation #hp wl.v *= #m wl.v
scoreboard players operation #hp wl.v /= #100 wl.v
scoreboard players set #k wl.v 6
scoreboard players operation #m wl.v = #rank wl.v
execute if score #m wl.v matches 17.. run scoreboard players set #m wl.v 16
scoreboard players operation #m wl.v *= #k wl.v
scoreboard players add #m wl.v 100
scoreboard players operation #dmg wl.v *= #m wl.v
scoreboard players operation #dmg wl.v /= #100 wl.v

execute store result storage wl:boss s.hp int 1 run scoreboard players get #hp wl.v
execute store result storage wl:boss s.dmg double .1 run scoreboard players get #dmg wl.v
function wl:boss/strong with storage wl:boss s
# what it hits with, in tenths, and what it cost
scoreboard players operation @s wl.max = #dmg wl.v
scoreboard players operation @s wl.fl = #souls wl.v
scoreboard players operation @s wl.wave = #rank wl.v
scoreboard players set #res wl.v -1
execute if score #rank wl.v matches 4.. run scoreboard players set #res wl.v 0
execute if score #rank wl.v matches 9.. run scoreboard players set #res wl.v 1
execute if score #rank wl.v matches 2.. run function wl:boss/trait {n:0}
execute if score #rank wl.v matches 5.. run function wl:boss/trait {n:1}
execute if score #rank wl.v matches 9.. run function wl:boss/trait {n:2}
execute if entity @s[tag=wl.t_armored] run scoreboard players add #res wl.v 1
execute if score #res wl.v matches 0 run effect give @s minecraft:resistance infinite 0 true
execute if score #res wl.v matches 1 run effect give @s minecraft:resistance infinite 1 true
execute if score #res wl.v matches 2 run effect give @s minecraft:resistance infinite 2 true
execute if entity @s[tag=wl.t_fast] run attribute @s minecraft:movement_speed modifier add wl:fast 0.25 add_multiplied_base
execute if entity @s[tag=wl.t_burning] run effect give @s minecraft:fire_resistance infinite 0 true
function wl:boss/name with storage wl:boss n
scoreboard players set #bar0 wl.v 0
execute if entity @e[type=minecraft:zombie,tag=wl.boss,scores={wl.bar=0}] run scoreboard players set #bar0 wl.v 1
scoreboard players set #bar1 wl.v 0
execute if entity @e[type=minecraft:zombie,tag=wl.boss,scores={wl.bar=1}] run scoreboard players set #bar1 wl.v 1
scoreboard players set #bar2 wl.v 0
execute if entity @e[type=minecraft:zombie,tag=wl.boss,scores={wl.bar=2}] run scoreboard players set #bar2 wl.v 1
scoreboard players set #bar3 wl.v 0
execute if entity @e[type=minecraft:zombie,tag=wl.boss,scores={wl.bar=3}] run scoreboard players set #bar3 wl.v 1
scoreboard players set @s wl.bar -1
execute if score @s wl.bar matches -1 if score #bar0 wl.v matches 0 run function wl:boss/bar_0
execute if score @s wl.bar matches -1 if score #bar1 wl.v matches 0 run function wl:boss/bar_1
execute if score @s wl.bar matches -1 if score #bar2 wl.v matches 0 run function wl:boss/bar_2
execute if score @s wl.bar matches -1 if score #bar3 wl.v matches 0 run function wl:boss/bar_3
summon minecraft:item_display ~ ~ ~ {Tags:["wl.bossbox","wl.new"]}
ride @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..1,limit=1] mount @s
scoreboard players operation @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6,limit=1] wl.fl = @s wl.fl
scoreboard players operation @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6,limit=1] wl.wave = @s wl.wave
execute if entity @s[tag=wl.b_butcher] run tag @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6,limit=1] add wl.b_butcher
execute if entity @s[tag=wl.b_brood] run tag @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6,limit=1] add wl.b_brood
execute if entity @s[tag=wl.b_jugger] run tag @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6,limit=1] add wl.b_jugger
execute if entity @s[tag=wl.b_storm] run tag @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6,limit=1] add wl.b_storm
execute if entity @s[tag=wl.b_overlord] run tag @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6,limit=1] add wl.b_overlord
execute if entity @s[tag=wl.ontop] run tag @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6,limit=1] add wl.ontop
tag @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6] remove wl.new
playsound wl:roar hostile @a ~ ~ ~ 5 .7
particle minecraft:soul ~ ~1 ~ .8 1.4 .8 .1 80
