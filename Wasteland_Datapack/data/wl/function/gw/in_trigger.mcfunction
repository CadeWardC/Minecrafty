execute if items entity @s contents * unless items entity @s contents *[minecraft:custom_data~{wl:"trigger"}] run function wl:gw/back
scoreboard players set #m wl.v 0
execute store result score #m wl.v if items entity @s contents *
execute store result score #n wl.v if items entity @a[tag=wl.who,limit=1] weapon.mainhand *
scoreboard players set #t wl.v 64
scoreboard players operation #t wl.v -= #m wl.v
scoreboard players operation #n wl.v < #t wl.v
execute if score #n wl.v matches ..0 run return run title @a[tag=wl.who] actionbar {"text": "No more fits in", "color": "yellow"}
execute if score #m wl.v matches 0 run item replace entity @s contents with minecraft:music_disc_blocks[minecraft:item_name={"text": "Trigger Group"},minecraft:item_model="wl:trigger",minecraft:lore=[{"text": "Gun part", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "trigger"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #m wl.v += #n wl.v
execute store result entity @s item.count int 1 run scoreboard players get #m wl.v
execute store result storage wl:gw n int 1 run scoreboard players get #n wl.v
execute as @a[tag=wl.who,limit=1] run function wl:gw/pay_trigger with storage wl:gw
title @a[tag=wl.who] actionbar [{"text":"Trigger Group x","color":"green"},{"score":{"name":"#m","objective":"wl.v"},"color":"green"}]
scoreboard players set #put wl.v 1
playsound minecraft:entity.item_frame.add_item block @a ~ ~ ~ .8 1
