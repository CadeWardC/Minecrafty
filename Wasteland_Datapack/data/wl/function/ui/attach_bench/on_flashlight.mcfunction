execute store success score #ok wl.v run function wl:ui/attach_bench/ok_flashlight with storage wl:gun h
execute if score #ok wl.v matches 0 run title @a[distance=..10] actionbar {"text": "The Flashlight does not fit this gun", "color": "red"}
execute if score #ok wl.v matches 0 run playsound minecraft:block.dispenser.fail block @a ~ ~ ~ .6 1
execute if score #ok wl.v matches 0 run return run function wl:ui/back {c:20}
execute store result score #n wl.v if items block ~ ~ ~ container.20 *
scoreboard players remove #n wl.v 1
execute if score #n wl.v matches 1.. run function wl:ui/count {c:20}
execute if score #n wl.v matches 1.. run function wl:ui/back {c:20}
item replace block ~ ~ ~ container.20 with minecraft:music_disc_5[minecraft:item_name={"text": "Flashlight", "color": "green"},minecraft:item_model="wl:flashlight",minecraft:rarity="common",!minecraft:jukebox_playable,minecraft:lore=[{"italic": false, "text": "Lights up the dark. Sneak to switch it: F on Java, Use on Bedrock", "color": "gray"}, {"italic": false, "text": "On your gun. Take it to get it off", "color": "white"}],minecraft:custom_data={"ui": 1b, "uk": "on_flashlight"},minecraft:max_stack_size=1]
data modify storage wl:gun h.rail set value "flashlight"
scoreboard players set #new wl.v 1
