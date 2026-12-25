# a gun in both hands: the one on the left goes into the backpack
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{gun:{}}] run return run function wl:gun/two
# F put the gun in the other hand: put both hands back as they were
execute anchored eyes run summon minecraft:item_display ~ ~ ~ {Tags:["wl.hands"]}
item replace entity @e[type=minecraft:item_display,tag=wl.hands,distance=..3,limit=1] contents from entity @s weapon.mainhand
item replace entity @s weapon.mainhand from entity @s weapon.offhand
item replace entity @s weapon.offhand from entity @e[type=minecraft:item_display,tag=wl.hands,distance=..3,limit=1] contents
kill @e[type=minecraft:item_display,tag=wl.hands,distance=..3]
function wl:gun/read
# sneaking: the button works what is under the barrel
execute if predicate wl:sneaking if data storage wl:gun h{rail:"launcher"} run return run function wl:gun/launch
execute if predicate wl:sneaking if data storage wl:gun h{rail:"flashlight"} run return run function wl:gun/switch
function wl:gun/reload_start
