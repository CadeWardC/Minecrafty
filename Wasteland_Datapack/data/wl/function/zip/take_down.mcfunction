scoreboard players set @a[tag=wl.who] wl.zf 0
function wl:zip/cut
execute as @a[tag=wl.who,limit=1] at @s run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Zip Line"},minecraft:item_model="wl:zip_line",minecraft:lore=[{"text": "Tap two Power Poles, up to 48 blocks apart. Ride it with an empty hand", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "zip_line"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
title @a[tag=wl.who] actionbar {"text": "Zip line taken down", "color": "yellow"}
