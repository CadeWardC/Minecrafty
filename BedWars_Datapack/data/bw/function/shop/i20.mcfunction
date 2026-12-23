scoreboard players set #cost bw.v 5
execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v 10
function bw:shop/pay_gold
execute unless score #ok bw.v matches 1 run return 0
give @s stick[enchantments={"minecraft:knockback":1},item_name="Knockback Stick",can_break={blocks:"#bw:breakable"}]
