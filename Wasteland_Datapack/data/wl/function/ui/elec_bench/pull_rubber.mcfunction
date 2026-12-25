$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"rubber"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.1 with minecraft:music_disc_stal[minecraft:item_name={"text": "Rubber"},minecraft:item_model="wl:rubber",minecraft:lore=[{"text": "Keeps the power in the wire", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "rubber"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:1}
