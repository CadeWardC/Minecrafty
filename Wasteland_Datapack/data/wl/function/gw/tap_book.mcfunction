data remove storage wl:ui d
execute store result score #barrel wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"barrel"}] 0
scoreboard players set #m wl.v 0
execute positioned ^-1.5 ^0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"barrel"}] store result score #m wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] contents *
execute store result storage wl:ui d.barrel int 1 run scoreboard players operation #barrel wl.v += #m wl.v
execute store result score #rifled_barrel wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"rifled_barrel"}] 0
scoreboard players set #m wl.v 0
execute positioned ^-1.5 ^0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"rifled_barrel"}] store result score #m wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] contents *
execute store result storage wl:ui d.rifled_barrel int 1 run scoreboard players operation #rifled_barrel wl.v += #m wl.v
execute store result score #bolt wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"bolt"}] 0
scoreboard players set #m wl.v 0
execute positioned ^-0.5 ^0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_bolt,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"bolt"}] store result score #m wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_bolt,distance=..0.3,limit=1] contents *
execute store result storage wl:ui d.bolt int 1 run scoreboard players operation #bolt wl.v += #m wl.v
execute store result score #receiver wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"receiver"}] 0
scoreboard players set #m wl.v 0
execute positioned ^0.5 ^0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_receiver,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"receiver"}] store result score #m wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_receiver,distance=..0.3,limit=1] contents *
execute store result storage wl:ui d.receiver int 1 run scoreboard players operation #receiver wl.v += #m wl.v
execute store result score #magazine wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"magazine"}] 0
scoreboard players set #m wl.v 0
execute positioned ^-0.5 ^-0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_magazine,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"magazine"}] store result score #m wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_magazine,distance=..0.3,limit=1] contents *
execute store result storage wl:ui d.magazine int 1 run scoreboard players operation #magazine wl.v += #m wl.v
execute store result score #trigger wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"trigger"}] 0
scoreboard players set #m wl.v 0
execute positioned ^0.5 ^-0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_trigger,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"trigger"}] store result score #m wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_trigger,distance=..0.3,limit=1] contents *
execute store result storage wl:ui d.trigger int 1 run scoreboard players operation #trigger wl.v += #m wl.v
execute store result score #stock wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"stock"}] 0
scoreboard players set #m wl.v 0
execute positioned ^1.5 ^0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_stock,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"stock"}] store result score #m wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_stock,distance=..0.3,limit=1] contents *
execute store result storage wl:ui d.stock int 1 run scoreboard players operation #stock wl.v += #m wl.v
execute store result score #steel wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"steel"}] 0
scoreboard players set #m wl.v 0
execute positioned ^-1.5 ^-0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"steel"}] store result score #m wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] contents *
execute store result storage wl:ui d.steel int 1 run scoreboard players operation #steel wl.v += #m wl.v
execute store result score #scrap wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"scrap"}] 0
scoreboard players set #m wl.v 0
execute positioned ^-1.5 ^-0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"scrap"}] store result score #m wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] contents *
execute store result storage wl:ui d.scrap int 1 run scoreboard players operation #scrap wl.v += #m wl.v
data modify storage wl:ui d.c84 set value "gray"
execute if score #barrel wl.v matches 1.. if score #receiver wl.v matches 1.. if score #magazine wl.v matches 1.. if score #trigger wl.v matches 1.. run data modify storage wl:ui d.c84 set value "green"
data modify storage wl:ui d.c85 set value "gray"
execute if score #barrel wl.v matches 1.. if score #receiver wl.v matches 1.. if score #trigger wl.v matches 1.. if score #steel wl.v matches 4.. run data modify storage wl:ui d.c85 set value "green"
data modify storage wl:ui d.c86 set value "gray"
execute if score #barrel wl.v matches 1.. if score #receiver wl.v matches 1.. if score #magazine wl.v matches 2.. if score #trigger wl.v matches 1.. if score #scrap wl.v matches 4.. run data modify storage wl:ui d.c86 set value "green"
data modify storage wl:ui d.c87 set value "gray"
execute if score #barrel wl.v matches 2.. if score #receiver wl.v matches 1.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. run data modify storage wl:ui d.c87 set value "green"
data modify storage wl:ui d.c88 set value "gray"
execute if score #barrel wl.v matches 2.. if score #bolt wl.v matches 1.. if score #receiver wl.v matches 1.. if score #magazine wl.v matches 1.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. run data modify storage wl:ui d.c88 set value "green"
data modify storage wl:ui d.c89 set value "gray"
execute if score #rifled_barrel wl.v matches 1.. if score #bolt wl.v matches 1.. if score #receiver wl.v matches 1.. if score #magazine wl.v matches 2.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. run data modify storage wl:ui d.c89 set value "green"
data modify storage wl:ui d.c90 set value "gray"
execute if score #rifled_barrel wl.v matches 2.. if score #bolt wl.v matches 1.. if score #receiver wl.v matches 1.. if score #magazine wl.v matches 1.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. if score #steel wl.v matches 2.. run data modify storage wl:ui d.c90 set value "green"
data modify storage wl:ui d.c91 set value "gray"
execute if score #rifled_barrel wl.v matches 2.. if score #bolt wl.v matches 2.. if score #receiver wl.v matches 2.. if score #magazine wl.v matches 4.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. if score #scrap wl.v matches 6.. run data modify storage wl:ui d.c91 set value "green"
execute as @a[tag=wl.who,limit=1] run function wl:ui/gun_bench/list_show with storage wl:ui d
