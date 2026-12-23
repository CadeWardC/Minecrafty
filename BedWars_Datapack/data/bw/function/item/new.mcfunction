tag @s add bw.seen
execute if items entity @s contents *[custom_data~{bws:1b}] run return run kill @s
execute if items entity @s contents #bw:perma run return run kill @s
execute if items entity @s contents #bw:junk run return run kill @s
execute if items entity @s contents #bw:placeable run item modify entity @s contents bw:placeable
