execute in bw:arena unless loaded -20 100 -520 run return run schedule function bw:lobby_wait 5t
execute in bw:arena unless loaded -20 100 -500 run return run schedule function bw:lobby_wait 5t
execute in bw:arena unless loaded -20 100 -480 run return run schedule function bw:lobby_wait 5t
execute in bw:arena unless loaded 0 100 -520 run return run schedule function bw:lobby_wait 5t
execute in bw:arena unless loaded 0 100 -500 run return run schedule function bw:lobby_wait 5t
execute in bw:arena unless loaded 0 100 -480 run return run schedule function bw:lobby_wait 5t
execute in bw:arena unless loaded 20 100 -520 run return run schedule function bw:lobby_wait 5t
execute in bw:arena unless loaded 20 100 -500 run return run schedule function bw:lobby_wait 5t
execute in bw:arena unless loaded 20 100 -480 run return run schedule function bw:lobby_wait 5t
execute unless score #lobby bw.v matches 1 in bw:arena run function bw:lobby_place
execute as @a[tag=bw.join] run function bw:player/to_lobby
tag @a remove bw.join
