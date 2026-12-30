execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"receiver"}] run return run function wl:gw/in_receiver
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand * run return run title @a[tag=wl.who] actionbar {"text": "Receiver: Gun Receiver", "color": "yellow"}
execute unless items entity @s contents * run return run title @a[tag=wl.who] actionbar {"text": "Receiver: Gun Receiver", "color": "yellow"}
function wl:gw/back
playsound minecraft:entity.item_frame.remove_item block @a ~ ~ ~ .8 1
