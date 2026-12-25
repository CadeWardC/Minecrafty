execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return run function wl:bench/fit_hold
function wl:gun/read
execute if data storage wl:gun h{mz:"choke"} run return run function wl:bench/fit
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"choke"}] 0
execute if score #n wl.v matches 0 run return run function wl:bench/fit_choke_missing
execute store success score #n wl.v run function wl:bench/fit_choke_ok with storage wl:gun h
execute if score #n wl.v matches 0 run return run function wl:bench/fit_choke_wrong
clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"choke"}] 1
data modify storage wl:ui o set from storage wl:gun h
data modify storage wl:gun h.mz set value "choke"
function wl:gun/make_it with storage wl:gun h
function wl:gun/stop
execute if data storage wl:ui o{mz:"silencer"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Silencer"},minecraft:item_model="wl:silencer",minecraft:lore=[{"text": "Few zombies hear you. 10% less damage", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "silencer"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{mz:"long_barrel"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Long Barrel"},minecraft:item_model="wl:long_barrel",minecraft:lore=[{"text": "Reaches 40% farther. Takes half a second to aim", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "long_barrel"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{mz:"bayonet"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Bayonet"},minecraft:item_model="wl:bayonet",minecraft:lore=[{"text": "Punch to stab, even with an empty gun", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "bayonet"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
data modify storage wl:ui d.msg set value "Fitted Choke"
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1.3
function wl:bench/fit
