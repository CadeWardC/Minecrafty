tag @s add wl.me
scoreboard players set #side wl.v -1
scoreboard players set #left wl.v 140
execute as @a[tag=wl.who,limit=1] at @s anchored eyes positioned ^ ^ ^ run function wl:sort/ray
# looked past it: the side they stand at
execute if score #side wl.v matches -1 as @a[tag=wl.who,limit=1] run function wl:sort/where
tag @s remove wl.me
execute if score #side wl.v matches 0 run scoreboard players operation #st wl.v = @s wl.s0
execute if score #side wl.v matches 1 run scoreboard players operation #st wl.v = @s wl.s1
execute if score #side wl.v matches 2 run scoreboard players operation #st wl.v = @s wl.s2
execute if score #side wl.v matches 3 run scoreboard players operation #st wl.v = @s wl.s3
data remove storage wl:sort msg
execute unless items entity @a[tag=wl.who,limit=1] weapon.mainhand * run function wl:sort/hand
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand * run function wl:sort/item
function wl:sort/look
playsound minecraft:block.lever.click block @a ~ ~ ~ .6 1.4
execute store result score #n wl.v run data get entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f
execute if entity @s[tag=wl.d_sorter] run scoreboard players set #most wl.v 3
execute if entity @s[tag=wl.d_sorter] run data modify storage wl:sort need set value {"text": "   No power, needs 10 W", "color": "red"}
execute if entity @s[tag=wl.d_sorter_pro] run scoreboard players set #most wl.v 9
execute if entity @s[tag=wl.d_sorter_pro] run data modify storage wl:sort need set value {"text": "   No power, needs 20 W", "color": "red"}
execute if entity @s[tag=wl.on] run data modify storage wl:sort need set value ""
title @a[tag=wl.who] actionbar ["",{nbt:"msg",storage:"wl:sort",interpret:true},{"text": "   Items ", "color": "gray"},{score:{name:"#n",objective:"wl.v"}},{"text": " of ", "color": "gray"},{score:{name:"#most",objective:"wl.v"}},{nbt:"need",storage:"wl:sort",interpret:true}]
