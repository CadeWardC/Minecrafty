$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"engine"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.14 with minecraft:music_disc_mall[minecraft:item_name={"text": "Engine"},minecraft:item_model="wl:engine",minecraft:lore=[{"text": "Vehicle part", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "engine"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:14}
