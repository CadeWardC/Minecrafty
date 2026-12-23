scoreboard players set #dim bw.v 0
execute in bw:arena run scoreboard players set #dim bw.v 1
execute if score #dim bw.v matches 0 run tag @a remove bw.join
execute if score #dim bw.v matches 0 run return run tellraw @a {text:"[Bed Wars] The void arena is not loaded yet. Save and quit, then open this world again (one time only).",color:"red"}
execute in bw:arena run forceload add -24 -524 23 -477
function bw:lobby_wait
