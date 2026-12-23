scoreboard players set @s bw.uto 0
function bw:util/mine
execute if entity @s[y_rotation=-45..45] align xyz run return run function bw:use/tower_south with storage bw:tmp tm
execute if entity @s[y_rotation=45..135] align xyz run return run function bw:use/tower_west with storage bw:tmp tm
execute if entity @s[y_rotation=135..-135] align xyz run return run function bw:use/tower_north with storage bw:tmp tm
execute align xyz run function bw:use/tower_east with storage bw:tmp tm
