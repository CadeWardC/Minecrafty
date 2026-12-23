execute unless score #state bw.v matches 5 run return 0
execute store result storage bw:tmp cl.i int 1 run scoreboard players get #clr bw.v
execute in bw:arena run function bw:clear/run with storage bw:tmp cl
scoreboard players add #clr bw.v 1
execute if score #clr bw.v matches ..63 run return run schedule function bw:clear/step 1t
execute in bw:arena run kill @e[type=!player,distance=0..,tag=!bw.lobby]
execute in bw:arena run forceload remove -128 -128 127 127
scoreboard players set #state bw.v 0
tellraw @a[tag=bw.in] {text:"Arena is clean. Ready for the next match!",color:"green"}
