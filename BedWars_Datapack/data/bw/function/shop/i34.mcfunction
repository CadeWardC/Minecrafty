scoreboard players set #cost bw.v 120
function bw:shop/pay_iron
execute unless score #ok bw.v matches 1 run return 0
give @s clay_ball[consumable={consume_seconds:0,animation:"none",has_consume_particles:false,sound:"minecraft:ui.button.click"},use_cooldown={seconds:0.5,cooldown_group:"bw:use"},item_model="minecraft:iron_golem_spawn_egg",item_name={text:"Dream Defender",color:"white"}]
