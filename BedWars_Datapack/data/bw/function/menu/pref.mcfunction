scoreboard players operation @s bw.pref = #c bw.v
scoreboard players remove @s bw.pref 100
tellraw @s {text:"Team preference saved.",color:"green"}
