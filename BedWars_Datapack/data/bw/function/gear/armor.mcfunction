execute if predicate {type:"minecraft:entity_properties",condition:"minecraft:entity_properties",entity:"this",predicate:{"minecraft:effects":{"minecraft:invisibility":{}}}} run return run function bw:gear/strip
execute if score @s bw.armor matches 0 run data modify storage bw:tmp tm.m set value "leather"
execute if score @s bw.armor matches 1 run data modify storage bw:tmp tm.m set value "chainmail"
execute if score @s bw.armor matches 2 run data modify storage bw:tmp tm.m set value "iron"
execute if score @s bw.armor matches 3 run data modify storage bw:tmp tm.m set value "diamond"
data modify storage bw:tmp tm.e set value '"minecraft:binding_curse":1'
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.prot matches 1 run data modify storage bw:tmp tm.e set value '"minecraft:binding_curse":1,"minecraft:protection":1'
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.prot matches 2 run data modify storage bw:tmp tm.e set value '"minecraft:binding_curse":1,"minecraft:protection":2'
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.prot matches 3 run data modify storage bw:tmp tm.e set value '"minecraft:binding_curse":1,"minecraft:protection":3'
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.prot matches 4 run data modify storage bw:tmp tm.e set value '"minecraft:binding_curse":1,"minecraft:protection":4'
function bw:gear/armor_set with storage bw:tmp tm
