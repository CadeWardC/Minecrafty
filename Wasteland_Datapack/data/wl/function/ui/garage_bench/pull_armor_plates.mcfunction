$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"armor_plates"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.5 with minecraft:music_disc_5[minecraft:item_name={"text": "Armor Plates"},minecraft:item_model="wl:armor_plates",minecraft:lore=[{"text": "The car takes half as much again", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "armor_plates"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:5}
