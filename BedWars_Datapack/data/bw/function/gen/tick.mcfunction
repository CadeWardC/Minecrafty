# 100 rate = base speed: 1 iron/s, 1 gold/3s. Emeralds (Forge III+) every 30s
scoreboard players operation @s bw.ia += @s bw.rate
scoreboard players operation @s bw.ga += @s bw.rate
scoreboard players operation @s bw.ea += @s bw.erate
execute if score @s bw.ia matches 2000.. run function bw:gen/iron
execute if score @s bw.ga matches 6000.. run function bw:gen/gold
execute if score @s bw.ea matches 600.. run function bw:gen/base_emerald
