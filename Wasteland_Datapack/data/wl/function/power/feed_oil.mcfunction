scoreboard players set #fed wl.v 0
execute if items entity @a[tag=wl.who,limit=1] weapon.mainhand *[minecraft:custom_data~{wl:"crude_oil"}] run function wl:power/feed_6
