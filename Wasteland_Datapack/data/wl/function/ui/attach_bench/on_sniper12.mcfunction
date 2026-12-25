execute store success score #ok wl.v run function wl:ui/attach_bench/ok_sniper12 with storage wl:gun h
execute if score #ok wl.v matches 0 run title @a[distance=..10] actionbar {"text": "The Long Range Scope does not fit this gun", "color": "red"}
execute if score #ok wl.v matches 0 run playsound minecraft:block.dispenser.fail block @a ~ ~ ~ .6 1
execute if score #ok wl.v matches 0 run return run function wl:ui/back {c:3}
execute store result score #n wl.v if items block ~ ~ ~ container.3 *
scoreboard players remove #n wl.v 1
execute if score #n wl.v matches 1.. run function wl:ui/count {c:3}
execute if score #n wl.v matches 1.. run function wl:ui/back {c:3}
item replace block ~ ~ ~ container.3 with minecraft:music_disc_5[minecraft:item_name={"text": "Long Range Scope", "color": "green"},minecraft:item_model="wl:sniper12",minecraft:rarity="common",!minecraft:jukebox_playable,minecraft:lore=[{"italic": false, "text": "12x, and reaches the farthest. Hunting Rifle only", "color": "gray"}, {"italic": false, "text": "On your gun. Take it to get it off", "color": "white"}],minecraft:custom_data={"ui": 1b, "uk": "on_sniper12"},minecraft:max_stack_size=1]
data modify storage wl:gun h.scope set value "sniper12"
scoreboard players set #new wl.v 1
