execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"steel"}] run return run function wl:gw/in_steel
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"scrap"}] run return run function wl:gw/in_scrap
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand * run return run title @a[tag=wl.who] actionbar {"text": "Frame: Steel Ingot or Scrap Metal", "color": "yellow"}
execute unless items entity @s contents * run return run title @a[tag=wl.who] actionbar {"text": "Frame: Steel Ingot or Scrap Metal", "color": "yellow"}
function wl:gw/back
playsound minecraft:entity.item_frame.remove_item block @a ~ ~ ~ .8 1
