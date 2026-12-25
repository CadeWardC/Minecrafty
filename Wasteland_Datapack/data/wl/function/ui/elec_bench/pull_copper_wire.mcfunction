$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"copper_wire"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.3 with minecraft:music_disc_wait[minecraft:item_name={"text": "Copper Wire"},minecraft:item_model="wl:copper_wire",minecraft:lore=[{"text": "For cables and machines", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "copper_wire"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:3}
