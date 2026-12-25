execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return run function wl:bench/fit_hold
function wl:gun/read
execute if data storage wl:gun h{rail:"bipod"} run return run function wl:bench/fit
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"bipod"}] 0
execute if score #n wl.v matches 0 run return run function wl:bench/fit_bipod_missing
execute store success score #n wl.v run function wl:bench/fit_bipod_ok with storage wl:gun h
execute if score #n wl.v matches 0 run return run function wl:bench/fit_bipod_wrong
clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"bipod"}] 1
data modify storage wl:ui o set from storage wl:gun h
data modify storage wl:gun h.rail set value "bipod"
function wl:gun/make_it with storage wl:gun h
function wl:gun/stop
execute if data storage wl:ui o{rail:"flashlight"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Flashlight"},minecraft:item_model="wl:flashlight",minecraft:lore=[{"text": "Lights up the dark. Aim and reload to switch it", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "flashlight"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{rail:"laser"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Laser"},minecraft:item_model="wl:laser",minecraft:lore=[{"text": "Twice as accurate without aiming", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "laser"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{rail:"launcher"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Grenade Launcher"},minecraft:item_model="wl:launcher",minecraft:lore=[{"text": "Aim and reload to fire a Grenade", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "launcher"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{rail:"foregrip"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Foregrip"},minecraft:item_model="wl:foregrip",minecraft:lore=[{"text": "Half the recoil", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "foregrip"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
data modify storage wl:ui d.msg set value "Fitted Bipod"
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1.3
function wl:bench/fit
