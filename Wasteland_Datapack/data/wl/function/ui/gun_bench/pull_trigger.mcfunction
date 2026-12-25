$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"trigger"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.22 with minecraft:music_disc_blocks[minecraft:item_name={"text": "Trigger Group"},minecraft:item_model="wl:trigger",minecraft:lore=[{"text": "Gun part", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "trigger"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:22}
