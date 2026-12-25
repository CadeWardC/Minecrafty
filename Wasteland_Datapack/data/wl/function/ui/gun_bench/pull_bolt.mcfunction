$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"bolt"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.2 with minecraft:music_disc_5[minecraft:item_name={"text": "Bolt Assembly"},minecraft:item_model="wl:bolt",minecraft:lore=[{"text": "For the big guns", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "bolt"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:2}
