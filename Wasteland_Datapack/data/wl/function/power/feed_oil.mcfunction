scoreboard players set #fed wl.v 0
execute if score #fed wl.v matches 0 if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"crude_oil"}] run function wl:power/feed_6
execute if score #fed wl.v matches 0 if items entity @a[tag=wl.who,limit=1] weapon.mainhand #minecraft:coals run function wl:power/feed_7
