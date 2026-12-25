execute store success score #ok wl.v run function wl:ui/attach_bench/ok_ext_mag with storage wl:gun h
execute if score #ok wl.v matches 0 run title @a[distance=..10] actionbar {"text": "The Extended Mag does not fit this gun", "color": "red"}
execute if score #ok wl.v matches 0 run playsound minecraft:block.dispenser.fail block @a ~ ~ ~ .6 1
execute if score #ok wl.v matches 0 run return run function wl:ui/back {c:21}
execute store result score #n wl.v if items block ~ ~ ~ container.21 *
scoreboard players remove #n wl.v 1
execute if score #n wl.v matches 1.. run function wl:ui/count {c:21}
execute if score #n wl.v matches 1.. run function wl:ui/back {c:21}
item replace block ~ ~ ~ container.21 with minecraft:music_disc_5[minecraft:item_name={"text": "Extended Mag", "color": "green"},minecraft:item_model="wl:ext_mag",minecraft:rarity="common",!minecraft:jukebox_playable,minecraft:lore=[{"italic": false, "text": "Half as many shots again", "color": "gray"}, {"italic": false, "text": "On your gun. Take it to get it off", "color": "white"}],minecraft:custom_data={"ui": 1b, "uk": "on_ext_mag"},minecraft:max_stack_size=1]
data modify storage wl:gun h.mg set value "ext_mag"
scoreboard players set #new wl.v 1
