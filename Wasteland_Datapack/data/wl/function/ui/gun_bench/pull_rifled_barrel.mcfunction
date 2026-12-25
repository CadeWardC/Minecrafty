$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"rifled_barrel"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.9 with minecraft:music_disc_5[minecraft:item_name={"text": "Rifled Barrel"},minecraft:item_model="wl:rifled_barrel",minecraft:lore=[{"text": "For the big guns", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "rifled_barrel"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:9}
