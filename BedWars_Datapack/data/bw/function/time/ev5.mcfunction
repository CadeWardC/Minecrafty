gamerule mob_griefing true
execute in bw:arena run gamerule mob_griefing true
execute as @e[type=marker,tag=bw.base,scores={bw.dead=0}] run function bw:time/dragon
execute as @e[type=marker,tag=bw.base,scores={bw.dead=0,bw.dragon=1}] run function bw:time/dragon
title @a[tag=bw.in] times 5 50 10
title @a[tag=bw.in] title {text:"SUDDEN DEATH",color:"red",bold:true}
