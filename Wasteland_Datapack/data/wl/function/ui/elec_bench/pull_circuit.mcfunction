$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"circuit"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.12 with minecraft:archer_pottery_sherd[minecraft:item_name={"text": "Circuit Board"},minecraft:item_model="wl:circuit",minecraft:lore=[{"text": "The brain of a machine", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "circuit"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:12}
