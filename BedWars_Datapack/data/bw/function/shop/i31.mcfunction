scoreboard players set #cost bw.v 2
function bw:shop/pay_emerald
execute unless score #ok bw.v matches 1 run return 0
give @s potion[item_name="Invisibility (30s)",potion_contents={custom_color:8356754,custom_effects:[{id:"minecraft:invisibility",amplifier:0,duration:600,show_particles:false}]}]
