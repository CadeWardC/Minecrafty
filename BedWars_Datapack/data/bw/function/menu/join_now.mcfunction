execute if entity @s[tag=bw.in] unless score @s bw.state matches 0 run return 0
tag @s add bw.join
function bw:lobby_build
