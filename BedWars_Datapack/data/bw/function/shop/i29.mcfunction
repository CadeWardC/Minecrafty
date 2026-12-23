scoreboard players set #cost bw.v 1
function bw:shop/pay_emerald
execute unless score #ok bw.v matches 1 run return 0
give @s potion[item_name="Speed II (45s)",potion_contents={custom_color:8171462,custom_effects:[{id:"minecraft:speed",amplifier:1,duration:900}]}]
