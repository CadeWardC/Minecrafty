scoreboard players set @a[tag=wl.who] wl.from 0
function wl:power/cut
execute as @a[tag=wl.who,limit=1] at @s run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Power Cable"},minecraft:item_model="wl:cable",minecraft:lore=[{"text": "Tap one machine, then the next. Reaches 16 blocks", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "cable"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
title @a[tag=wl.who] actionbar {"text": "Cable taken down", "color": "yellow"}
function wl:power/again
