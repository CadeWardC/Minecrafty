# Ends the match, sends everybody to the lobby and wipes the arena
execute if score #state bw.v matches 0 run return run tellraw @s {text:"Nothing to reset: the arena is already clear.",color:"gray"}
execute if score #state bw.v matches 5 run return 0
scoreboard players set #state bw.v 5
schedule clear bw:start/wait
scoreboard objectives setdisplay sidebar
execute as @a[tag=bw.in,scores={bw.state=1..}] run clear @s
execute as @a[tag=bw.in] run function bw:player/to_lobby
execute if data storage bw:cfg rules run function bw:rules/restore
execute in bw:arena run kill @e[type=!player,distance=0..,tag=!bw.lobby]
scoreboard players set #clr bw.v 0
tellraw @a[tag=bw.in] {text:"Resetting the arena...",color:"gray"}
function bw:clear/step
