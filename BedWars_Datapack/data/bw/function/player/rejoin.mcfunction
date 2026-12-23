scoreboard players set @s bw.leave 0
scoreboard players set @s bw.menu 0
execute unless entity @s[tag=bw.in] run return 0
execute if score @s bw.state matches 0 run return run function bw:player/to_lobby
# Still the same match: come back through the respawn timer. Otherwise go to the lobby.
execute if score #state bw.v matches 3 if score @s bw.gid = #gid bw.v if score @s bw.state matches 1..2 run return run function bw:player/start_respawn
execute if score #state bw.v matches 3 if score @s bw.gid = #gid bw.v if score @s bw.state matches 3 run return 0
clear @s
function bw:player/to_lobby
