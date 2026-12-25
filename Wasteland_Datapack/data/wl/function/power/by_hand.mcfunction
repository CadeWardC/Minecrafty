execute if entity @s[tag=wl.open] run title @a[tag=wl.who] actionbar {"text": "No power. You pull it shut by hand", "color": "yellow"}
execute if entity @s[tag=!wl.open] run title @a[tag=wl.who] actionbar {"text": "No power. You push it open by hand", "color": "yellow"}
tag @e[type=minecraft:item_display,tag=wl.d_gate] remove wl.want
function wl:power/want
scoreboard players set #up wl.v 1
execute if entity @s[tag=wl.open] run scoreboard players set #up wl.v 0
execute if score #up wl.v matches 1 run tag @e[type=minecraft:item_display,tag=wl.d_gate,tag=wl.want] add wl.hand
execute if score #up wl.v matches 0 run tag @e[type=minecraft:item_display,tag=wl.d_gate,tag=wl.want] remove wl.hand
function wl:power/gates
