execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"stock"}] run return run function wl:gw/in_stock
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand * run return run title @a[tag=wl.who] actionbar {"text": "Stock: Gun Stock", "color": "yellow"}
execute unless items entity @s contents * run return run title @a[tag=wl.who] actionbar {"text": "Stock: Gun Stock", "color": "yellow"}
function wl:gw/back
playsound minecraft:entity.item_frame.remove_item block @a ~ ~ ~ .8 1
