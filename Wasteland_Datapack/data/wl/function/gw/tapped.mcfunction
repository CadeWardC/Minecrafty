execute on target run tag @s add wl.who
data remove entity @s interaction
execute if entity @s[tag=wl.gi_barrel] rotated as @s positioned ^1.5 ^-0.05 ^-.16 as @e[type=minecraft:item_display,tag=wl.gwb,distance=..0.4,limit=1] at @s run function wl:gw/tap_barrel
execute if entity @s[tag=wl.gi_bolt] rotated as @s positioned ^0.5 ^-0.05 ^-.16 as @e[type=minecraft:item_display,tag=wl.gwb,distance=..0.4,limit=1] at @s run function wl:gw/tap_bolt
execute if entity @s[tag=wl.gi_receiver] rotated as @s positioned ^-0.5 ^-0.05 ^-.16 as @e[type=minecraft:item_display,tag=wl.gwb,distance=..0.4,limit=1] at @s run function wl:gw/tap_receiver
execute if entity @s[tag=wl.gi_stock] rotated as @s positioned ^-1.5 ^-0.05 ^-.16 as @e[type=minecraft:item_display,tag=wl.gwb,distance=..0.4,limit=1] at @s run function wl:gw/tap_stock
execute if entity @s[tag=wl.gi_extra] rotated as @s positioned ^1.5 ^0.95 ^-.16 as @e[type=minecraft:item_display,tag=wl.gwb,distance=..0.4,limit=1] at @s run function wl:gw/tap_extra
execute if entity @s[tag=wl.gi_magazine] rotated as @s positioned ^0.5 ^0.95 ^-.16 as @e[type=minecraft:item_display,tag=wl.gwb,distance=..0.4,limit=1] at @s run function wl:gw/tap_magazine
execute if entity @s[tag=wl.gi_trigger] rotated as @s positioned ^-0.5 ^0.95 ^-.16 as @e[type=minecraft:item_display,tag=wl.gwb,distance=..0.4,limit=1] at @s run function wl:gw/tap_trigger
execute if entity @s[tag=wl.gi_result] rotated as @s positioned ^-1.5 ^0.95 ^-.16 as @e[type=minecraft:item_display,tag=wl.gwb,distance=..0.4,limit=1] at @s run function wl:gw/tap_result
tag @a[tag=wl.who] remove wl.who
