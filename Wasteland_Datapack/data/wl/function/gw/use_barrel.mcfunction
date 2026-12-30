execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"barrel"}] run return run function wl:gw/in_barrel
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"rifled_barrel"}] run return run function wl:gw/in_rifled_barrel
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand * run return run title @a[tag=wl.who] actionbar {"text": "Barrel: Gun Barrel or Rifled Barrel", "color": "yellow"}
execute unless items entity @s contents * run return run title @a[tag=wl.who] actionbar {"text": "Barrel: Gun Barrel or Rifled Barrel", "color": "yellow"}
function wl:gw/back
playsound minecraft:entity.item_frame.remove_item block @a ~ ~ ~ .8 1
