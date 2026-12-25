$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"magazine"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.20 with minecraft:music_disc_chirp[minecraft:item_name={"text": "Magazine"},minecraft:item_model="wl:magazine",minecraft:lore=[{"text": "Gun part", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "magazine"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:20}
