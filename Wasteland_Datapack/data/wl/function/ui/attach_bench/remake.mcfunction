data modify storage wl:ui keep set from storage wl:gun h
data modify storage wl:ui old set from block ~ ~ ~ Items[{Slot:12b}].components
summon minecraft:armor_stand ~ ~ ~ {Marker:1b,Invisible:1b,Silent:1b,Tags:["wl.hand"]}
execute as @e[type=armor_stand,tag=wl.hand,distance=..1,limit=1] run function wl:gun/make_it
item replace block ~ ~ ~ container.12 from entity @e[type=armor_stand,tag=wl.hand,distance=..1,limit=1] weapon.mainhand
kill @e[type=armor_stand,tag=wl.hand,distance=..1]
execute if data storage wl:ui old."minecraft:custom_name" run data modify block ~ ~ ~ Items[{Slot:12b}].components."minecraft:custom_name" set from storage wl:ui old."minecraft:custom_name"
execute if data storage wl:ui old."minecraft:enchantments" run data modify block ~ ~ ~ Items[{Slot:12b}].components."minecraft:enchantments" set from storage wl:ui old."minecraft:enchantments"
function wl:ui/attach_bench/number
playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1.3
