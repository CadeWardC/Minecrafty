execute as @e[type=marker,tag=bw.base] run function bw:side/team
execute if score #n bw.v matches ..8 run function bw:side/narrow with storage bw:side
execute if score #n bw.v matches 9.. run function bw:side/wide with storage bw:side
