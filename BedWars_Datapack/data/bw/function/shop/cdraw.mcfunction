# @s = the player nearest to the chest, position = the chest
function bw:util/mine
execute if score #big bw.v matches 0 if score #pg bw.v matches 1 run return run function bw:shop/cd0_1 with storage bw:tmp tm
execute if score #big bw.v matches 1 if score #pg bw.v matches 1 run return run function bw:shop/cd1_1 with storage bw:tmp tm
execute if score #big bw.v matches 0 if score #pg bw.v matches 2 run return run function bw:shop/cd0_2 with storage bw:tmp tm
execute if score #big bw.v matches 1 if score #pg bw.v matches 2 run return run function bw:shop/cd1_2 with storage bw:tmp tm
execute if score #big bw.v matches 0 if score #pg bw.v matches 3 run return run function bw:shop/cd0_3 with storage bw:tmp tm
execute if score #big bw.v matches 1 if score #pg bw.v matches 3 run return run function bw:shop/cd1_3 with storage bw:tmp tm
execute if score #big bw.v matches 0 if score #pg bw.v matches 4 run return run function bw:shop/cd0_4 with storage bw:tmp tm
execute if score #big bw.v matches 1 if score #pg bw.v matches 4 run return run function bw:shop/cd1_4 with storage bw:tmp tm
execute if score #big bw.v matches 0 if score #pg bw.v matches 5 run return run function bw:shop/cd0_5 with storage bw:tmp tm
execute if score #big bw.v matches 1 if score #pg bw.v matches 5 run return run function bw:shop/cd1_5 with storage bw:tmp tm
execute if score #big bw.v matches 0 if score #pg bw.v matches 6 run return run function bw:shop/cd0_6 with storage bw:tmp tm
execute if score #big bw.v matches 1 if score #pg bw.v matches 6 run return run function bw:shop/cd1_6 with storage bw:tmp tm
function bw:shop/cdraw_upg
