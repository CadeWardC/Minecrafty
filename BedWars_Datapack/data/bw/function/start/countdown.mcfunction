scoreboard players remove #cd bw.v 1
execute if score #cd bw.v matches ..0 run return run function bw:start/go
title @a[tag=bw.in] times 0 25 5
title @a[tag=bw.in] subtitle {text:"Get ready!",color:"yellow"}
title @a[tag=bw.in] title {score:{name:"#cd",objective:"bw.v"},color:"red",bold:true}
execute as @a[tag=bw.in] at @s run playsound block.note_block.hat master @s
