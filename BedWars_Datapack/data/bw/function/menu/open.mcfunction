execute if score #size bw.v matches 1 run data modify storage bw:tmp m.mode set value "Free for All (every player gets an island)"
execute if score #size bw.v matches 2 run data modify storage bw:tmp m.mode set value "Teams of 2"
execute if score #size bw.v matches 3 run data modify storage bw:tmp m.mode set value "Teams of 3"
execute if score #size bw.v matches 4 run data modify storage bw:tmp m.mode set value "Teams of 4"
function bw:menu/names
execute store result score #n bw.v if entity @a[tag=bw.in]
execute store result storage bw:tmp m.n int 1 run scoreboard players get #n bw.v
data modify storage bw:tmp m.st set value "Waiting for players"
execute if score #state bw.v matches 1.. run data modify storage bw:tmp m.st set value "Match in progress"
function bw:menu/show with storage bw:tmp m
