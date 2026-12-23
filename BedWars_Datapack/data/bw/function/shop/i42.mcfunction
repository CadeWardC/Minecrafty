scoreboard players set #cost bw.v 24
function bw:shop/pay_iron
execute unless score #ok bw.v matches 1 run return 0
give @s brick[consumable={consume_seconds:0,animation:"none",has_consume_particles:false,sound:"minecraft:ui.button.click"},use_cooldown={seconds:0.5,cooldown_group:"bw:use"},item_model="minecraft:chest",item_name={text:"Popup Tower",color:"yellow"}]
