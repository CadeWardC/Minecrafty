execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return run function wl:bench/fit_hold
function wl:gun/read
execute if data storage wl:gun h{mg:"shell_holder"} run return run function wl:bench/fit
execute store result score #n wl.v run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"shell_holder"}] 0
execute if score #n wl.v matches 0 run return run function wl:bench/fit_shell_holder_missing
execute store success score #n wl.v run function wl:bench/fit_shell_holder_ok with storage wl:gun h
execute if score #n wl.v matches 0 run return run function wl:bench/fit_shell_holder_wrong
clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"shell_holder"}] 1
data modify storage wl:ui o set from storage wl:gun h
data modify storage wl:gun h.mg set value "shell_holder"
function wl:gun/make_it with storage wl:gun h
function wl:gun/stop
execute if data storage wl:ui o{mg:"ext_mag"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Extended Mag"},minecraft:item_model="wl:ext_mag",minecraft:lore=[{"text": "Half as many shots again", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "ext_mag"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
execute if data storage wl:ui o{mg:"quick_mag"} run give @s minecraft:music_disc_5[minecraft:item_name={"text": "Quick Mag"},minecraft:item_model="wl:quick_mag",minecraft:lore=[{"text": "Reloads 40% faster", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "quick_mag"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
data modify storage wl:ui d.msg set value "Fitted Shell Holder"
data modify storage wl:ui d.col set value "green"
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1.3
function wl:bench/fit
