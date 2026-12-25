# they clicked it with something on the mouse: that lies here now
execute if items block ~ ~ ~ container.26 * run function wl:ui/garage_bench/sort {c:26}
function wl:ui/who {uk:"book"}
item replace block ~ ~ ~ container.26 with minecraft:music_disc_5[minecraft:item_model="wl:ui_book",!minecraft:jukebox_playable,minecraft:item_name={"text": "Recipes", "color": "gold"},minecraft:lore=[{"italic": false, "text": "Click to see what you can build", "color": "gray"}, {"italic": false, "text": "and to fill in the parts you have", "color": "gray"}],minecraft:custom_data={"ui": 1b, "uk": "book"},minecraft:max_stack_size=1]
execute if score #took wl.v matches 1 as @a[tag=wl.took,limit=1] run function wl:ui/garage_bench/list
