execute store success score #ok wl.v run function wl:ui/attach_bench/ok_compact with storage wl:gun h
execute if score #ok wl.v matches 0 run title @a[distance=..10] actionbar {"text": "The Compact Scope does not fit this gun", "color": "red"}
execute if score #ok wl.v matches 0 run playsound minecraft:block.dispenser.fail block @a ~ ~ ~ .6 1
execute if score #ok wl.v matches 0 run return run function wl:ui/back {c:3}
execute store result score #n wl.v if items block ~ ~ ~ container.3 *
scoreboard players remove #n wl.v 1
execute if score #n wl.v matches 1.. run function wl:ui/count {c:3}
execute if score #n wl.v matches 1.. run function wl:ui/back {c:3}
item replace block ~ ~ ~ container.3 with minecraft:music_disc_5[minecraft:item_name={"text": "Compact Scope", "color": "green"},minecraft:item_model="wl:compact",minecraft:rarity="common",!minecraft:jukebox_playable,minecraft:lore=[{"italic": false, "text": "1.6x. Magnum, SMG, rifles and LMG", "color": "gray"}, {"italic": false, "text": "On your gun. Take it to get it off", "color": "white"}],minecraft:custom_data={"ui": 1b, "uk": "on_compact"},minecraft:max_stack_size=1]
data modify storage wl:gun h.scope set value "compact"
scoreboard players set #new wl.v 1
