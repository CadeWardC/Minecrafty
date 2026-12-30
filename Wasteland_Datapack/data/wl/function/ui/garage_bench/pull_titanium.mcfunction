$execute store result score #n wl.v run clear @s *[minecraft:custom_data~{wl:"titanium"}] $(n)
execute if score #n wl.v matches ..0 run return 0
execute if score #m wl.v matches ..0 run item replace block ~ ~ ~ container.23 with minecraft:arms_up_pottery_sherd[minecraft:item_name={"text": "Titanium"},minecraft:item_model="wl:titanium",minecraft:lore=[{"text": "Light and very strong. For the best things", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "titanium"},minecraft:max_stack_size=64,minecraft:rarity="common",!minecraft:jukebox_playable]
scoreboard players operation #n wl.v += #m wl.v
function wl:ui/count {c:23}
