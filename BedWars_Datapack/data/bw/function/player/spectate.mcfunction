tag @s add bw.in
scoreboard players set @s bw.state 3
scoreboard players operation @s bw.gid = #gid bw.v
gamemode spectator @s
execute in bw:arena run tp @s 0 95 0
