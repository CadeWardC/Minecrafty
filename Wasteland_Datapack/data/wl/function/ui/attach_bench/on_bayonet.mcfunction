execute store success score #ok wl.v run function wl:ui/attach_bench/ok_bayonet with storage wl:gun h
execute if score #ok wl.v matches 0 run title @a[distance=..10] actionbar {"text": "The Bayonet does not fit this gun", "color": "red"}
execute if score #ok wl.v matches 0 run playsound minecraft:block.dispenser.fail block @a ~ ~ ~ .6 1
execute if score #ok wl.v matches 0 run return run function wl:ui/back {c:10}
execute store result score #n wl.v if items block ~ ~ ~ container.10 *
scoreboard players remove #n wl.v 1
execute if score #n wl.v matches 1.. run function wl:ui/count {c:10}
execute if score #n wl.v matches 1.. run function wl:ui/back {c:10}
item replace block ~ ~ ~ container.10 with minecraft:music_disc_5[minecraft:item_name={"text": "Bayonet", "color": "green"},minecraft:item_model="wl:bayonet",minecraft:rarity="common",!minecraft:jukebox_playable,minecraft:lore=[{"italic": false, "text": "Stabs whatever you hit up close, even with an empty gun", "color": "gray"}, {"italic": false, "text": "On your gun. Take it to get it off", "color": "white"}],minecraft:custom_data={"ui": 1b, "uk": "on_bayonet"},minecraft:max_stack_size=1]
data modify storage wl:gun h.mz set value "bayonet"
scoreboard players set #new wl.v 1
