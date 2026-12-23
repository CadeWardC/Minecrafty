execute store result storage bw:tmp g.s int 1 run scoreboard players get #dt bw.v
execute if score #dtier bw.v matches 0 run data modify storage bw:tmp g.t set value "I"
execute if score #dtier bw.v matches 1 run data modify storage bw:tmp g.t set value "II"
execute if score #dtier bw.v matches 2 run data modify storage bw:tmp g.t set value "III"
execute as @e[type=text_display,tag=bw.dtxt] run function bw:gen/label_d with storage bw:tmp g
execute store result storage bw:tmp g.s int 1 run scoreboard players get #et bw.v
execute if score #etier bw.v matches 0 run data modify storage bw:tmp g.t set value "I"
execute if score #etier bw.v matches 1 run data modify storage bw:tmp g.t set value "II"
execute if score #etier bw.v matches 2 run data modify storage bw:tmp g.t set value "III"
execute as @e[type=text_display,tag=bw.etxt] run function bw:gen/label_e with storage bw:tmp g
