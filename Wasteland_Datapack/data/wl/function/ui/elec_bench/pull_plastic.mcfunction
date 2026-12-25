$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"plastic"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.10 with minecraft:music_disc_strad[minecraft:item_name={"text": "Plastic"},minecraft:item_model="wl:plastic",minecraft:lore=[{"text": "Out of a refinery. Gun parts, armor, medicine", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "plastic"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:10}
