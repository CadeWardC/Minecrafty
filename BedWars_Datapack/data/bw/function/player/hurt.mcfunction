advancement revoke @s only bw:hurt
execute unless score @s bw.state matches 1 run return 0
scoreboard players set #a bw.v 0
execute on attacker if entity @s[type=player] run scoreboard players operation #a bw.v = @s bw.id
execute if score #a bw.v matches 0 run return 0
execute if score #a bw.v = @s bw.id run return 0
scoreboard players operation @s bw.lhit = #a bw.v
scoreboard players set @s bw.lht 200
effect clear @s invisibility
