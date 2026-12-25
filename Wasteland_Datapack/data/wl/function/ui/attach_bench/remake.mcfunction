data modify storage wl:ui keep set from storage wl:gun h
summon minecraft:armor_stand ~ ~ ~ {Marker:1b,Invisible:1b,Silent:1b,Tags:["wl.hand"]}
execute as @e[type=armor_stand,tag=wl.hand,distance=..1,limit=1] run function wl:gun/make_it
item replace block ~ ~ ~ container.12 from entity @e[type=armor_stand,tag=wl.hand,distance=..1,limit=1] weapon.mainhand
kill @e[type=armor_stand,tag=wl.hand,distance=..1]
function wl:ui/attach_bench/number
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1.3
