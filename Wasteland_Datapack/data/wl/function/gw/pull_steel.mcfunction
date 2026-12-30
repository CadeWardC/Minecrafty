$execute store result score #n wl.v run clear @a[tag=wl.who,limit=1] *[minecraft:custom_data~{wl:"steel"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches 0 run item replace entity @s contents with minecraft:music_disc_otherside[minecraft:item_name={"text": "Steel Ingot"},minecraft:item_model="wl:steel",minecraft:lore=[{"text": "Guns, cars and walls start here", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "steel"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #m wl.v += #n wl.v
execute store result entity @s item.count int 1 run scoreboard players get #m wl.v
