# Once a second per living player: put back anything permanent that is missing
clear @s *[custom_data~{bws:1b}]
clear @s #bw:junk
execute unless items entity @s container.* #minecraft:swords unless items entity @s weapon.offhand #minecraft:swords unless items entity @s player.cursor #minecraft:swords run give @s wooden_sword[unbreakable={},can_break={blocks:"#bw:breakable"},tooltip_display={hidden_components:["minecraft:can_break","minecraft:can_place_on","minecraft:unbreakable","minecraft:dyed_color"]}]
execute if items entity @s container.* stone_sword run clear @s wooden_sword
execute if items entity @s container.* iron_sword run clear @s wooden_sword
execute if items entity @s container.* diamond_sword run clear @s wooden_sword
execute if score @s bw.pick matches 1.. unless items entity @s container.* #minecraft:pickaxes unless items entity @s weapon.offhand #minecraft:pickaxes unless items entity @s player.cursor #minecraft:pickaxes run function bw:gear/pick
execute if score @s bw.axe matches 1.. unless items entity @s container.* #minecraft:axes unless items entity @s weapon.offhand #minecraft:axes unless items entity @s player.cursor #minecraft:axes run function bw:gear/axe
execute if score @s bw.shears matches 1.. unless items entity @s container.* shears unless items entity @s weapon.offhand shears unless items entity @s player.cursor shears run give @s shears[unbreakable={},can_break={blocks:"#bw:breakable"},tooltip_display={hidden_components:["minecraft:can_break","minecraft:can_place_on","minecraft:unbreakable","minecraft:dyed_color"]}]
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.sharp matches 1.. run function bw:gear/sharp
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.haste matches 1 run effect give @s haste 4 0 true
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.haste matches 2 run effect give @s haste 4 1 true
execute unless items entity @s armor.head * run function bw:gear/armor
execute if items entity @s armor.head * if predicate {type:"minecraft:entity_properties",condition:"minecraft:entity_properties",entity:"this",predicate:{"minecraft:effects":{"minecraft:invisibility":{}}}} run function bw:gear/strip
