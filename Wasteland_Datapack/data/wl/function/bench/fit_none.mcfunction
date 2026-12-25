execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return run function wl:bench/fit_hold
function wl:gun/read
execute if data storage wl:gun h{scope:"none",sil:0,rail:"none",big:0} run return run function wl:bench/fit_bare
data modify storage wl:ui o set from storage wl:gun h
data merge storage wl:gun {h:{scope:"none",sil:0,rail:"none",big:0}}
function wl:gun/make_it with storage wl:gun h
function wl:gun/stop
execute if data storage wl:ui o{scope:"red_dot"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Red Dot Sight"},minecraft:item_model="wl:red_dot",minecraft:lore=[{"text": "Fits every gun", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "red_dot"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{scope:"scope"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Rifle Scope"},minecraft:item_model="wl:scope",minecraft:lore=[{"text": "Magnum, rifles and LMG", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "scope"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{scope:"sniper"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Sniper Scope"},minecraft:item_model="wl:sniper",minecraft:lore=[{"text": "Hunting rifle only", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "sniper"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{sil:1} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Silencer"},minecraft:item_model="wl:silencer",minecraft:lore=[{"text": "Few zombies hear you. 10% less damage", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "silencer"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{big:1} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Extended Mag"},minecraft:item_model="wl:ext_mag",minecraft:lore=[{"text": "Half as many shots again", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ext_mag"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{rail:"flashlight"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Flashlight"},minecraft:item_model="wl:flashlight",minecraft:lore=[{"text": "Lights up the dark. Aim and reload to switch it", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "flashlight"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{rail:"laser"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Laser"},minecraft:item_model="wl:laser",minecraft:lore=[{"text": "Twice as accurate without aiming", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "laser"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{rail:"launcher"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Grenade Launcher"},minecraft:item_model="wl:launcher",minecraft:lore=[{"text": "Aim and reload to fire a Grenade", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "launcher"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
data modify storage wl:ui d.msg set value "Everything taken off"
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1.3
function wl:bench/fit
