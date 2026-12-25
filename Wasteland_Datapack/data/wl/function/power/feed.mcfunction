scoreboard players set #fed wl.v 0
execute if score #fed wl.v matches 0 if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:raw_iron run function wl:power/feed_0
execute if score #fed wl.v matches 0 if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_relic[minecraft:custom_data~{wl:"scrap"}] run function wl:power/feed_1
execute if score #fed wl.v matches 0 if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:raw_copper run function wl:power/feed_2
execute if score #fed wl.v matches 0 if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:music_disc_bounce[minecraft:custom_data~{wl:"old_tire"}] run function wl:power/feed_3
execute if score #fed wl.v matches 0 if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:bone run function wl:power/feed_4
execute if score #fed wl.v matches 0 if items entity @a[tag=wl.who,limit=1] weapon.mainhand minecraft:gravel run function wl:power/feed_5
