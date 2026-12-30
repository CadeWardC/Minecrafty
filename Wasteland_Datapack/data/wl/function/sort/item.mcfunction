data modify storage wl:sort i set from entity @a[tag=wl.who,limit=1] SelectedItem
data modify storage wl:sort i.count set value 1
data modify storage wl:sort k set from storage wl:sort i.id
data modify storage wl:sort k set from storage wl:sort i.components."minecraft:custom_data".wl
function wl:sort/find with storage wl:sort
execute if score #was wl.v matches 0.. run return run function wl:sort/off with storage wl:sort
execute store result score #n wl.v run data get entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f
execute if entity @s[tag=wl.d_sorter] if score #n wl.v matches 3.. run return run data modify storage wl:sort msg set value {"text": "Full: it tells 3 items apart. An Advanced Sorter takes 9", "color": "red"}
execute if entity @s[tag=wl.d_sorter_pro] if score #n wl.v matches 9.. run return run data modify storage wl:sort msg set value {"text": "Full: it tells 9 items apart", "color": "red"}
data modify storage wl:sort e set value {}
data modify storage wl:sort e.k set from storage wl:sort k
data modify storage wl:sort e.i set from storage wl:sort i
execute if score #side wl.v matches 0 run data modify storage wl:sort e.s set value 0
execute if score #side wl.v matches 1 run data modify storage wl:sort e.s set value 1
execute if score #side wl.v matches 2 run data modify storage wl:sort e.s set value 2
execute if score #side wl.v matches 3 run data modify storage wl:sort e.s set value 3
data modify entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f append from storage wl:sort e
execute if score #st wl.v matches 0 run function wl:sort/open
execute if score #side wl.v matches 0 run data modify storage wl:sort msg set value {"text": "South: it goes out here", "color": "green"}
execute if score #side wl.v matches 1 run data modify storage wl:sort msg set value {"text": "West: it goes out here", "color": "green"}
execute if score #side wl.v matches 2 run data modify storage wl:sort msg set value {"text": "North: it goes out here", "color": "green"}
execute if score #side wl.v matches 3 run data modify storage wl:sort msg set value {"text": "East: it goes out here", "color": "green"}
