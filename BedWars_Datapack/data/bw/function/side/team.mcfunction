data modify storage bw:tmp tm2 set from entity @s data
data modify storage bw:tmp tm2.s set value '{text:"✔",color:"green",bold:true}'
execute if score @s bw.bed matches 0 store result storage bw:tmp tm2.k int 1 run scoreboard players get @s bw.alive
execute if score @s bw.bed matches 0 run function bw:side/alive with storage bw:tmp tm2
execute if score @s bw.dead matches 1 run data modify storage bw:tmp tm2.s set value '{text:"✘",color:"red",bold:true}'
function bw:side/team_set with storage bw:tmp tm2
