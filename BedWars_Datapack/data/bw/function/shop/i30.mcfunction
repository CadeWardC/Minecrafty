scoreboard players set #cost bw.v 1
function bw:shop/pay_emerald
execute unless score #ok bw.v matches 1 run return 0
give @s potion[item_name="Jump Boost V (45s)",potion_contents={custom_color:2293580,custom_effects:[{id:"minecraft:jump_boost",amplifier:4,duration:900}]}]
