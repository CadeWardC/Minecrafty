execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return run function wl:bench/fit_hold
function wl:gun/read
execute if data storage wl:gun h{scope:"scope"} run return run function wl:bench/fit
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"scope"}] 0
execute if score #n wl.v matches 0 run return run function wl:bench/fit_scope_missing
execute store success score #n wl.v run function wl:bench/fit_scope_ok with storage wl:gun h
execute if score #n wl.v matches 0 run return run function wl:bench/fit_scope_wrong
clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"scope"}] 1
data modify storage wl:ui o set from storage wl:gun h
data modify storage wl:gun h.scope set value "scope"
function wl:gun/make_it with storage wl:gun h
function wl:gun/stop
execute if data storage wl:ui o{scope:"red_dot"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Red Dot Sight"},minecraft:item_model="wl:red_dot",minecraft:lore=[{"text": "Fits every gun", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "red_dot"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{scope:"sniper"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Sniper Scope"},minecraft:item_model="wl:sniper",minecraft:lore=[{"text": "Hunting rifle only", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "sniper"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
data modify storage wl:ui d.msg set value "Fitted Rifle Scope"
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1.3
function wl:bench/fit
