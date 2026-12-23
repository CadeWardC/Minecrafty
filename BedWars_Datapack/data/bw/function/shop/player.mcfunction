execute store result score #q bw.v run clear @s *[custom_data~{bws:1b}] 0
execute if score #q bw.v matches ..0 run return 0
scoreboard players set #b bw.v 0
function bw:shop/which
clear @s *[custom_data~{bws:1b}]
execute unless score #state bw.v matches 3 run return 0
execute if score #b bw.v matches 1..6 run return run function bw:shop/tab
execute if score #b bw.v matches 10.. run function bw:shop/buy
