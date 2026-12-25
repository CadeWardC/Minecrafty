$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"suspension"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.19 with minecraft:music_disc_5[minecraft:item_name={"text": "Suspension"},minecraft:item_model="wl:suspension",minecraft:lore=[{"text": "Vehicle part", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "suspension"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:19}
