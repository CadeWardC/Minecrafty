scoreboard players remove @s bw.rt 1
title @s subtitle ["",{text:"You will respawn in ",color:"yellow"},{score:{name:"@s",objective:"bw.rt"},color:"red"},{text:" seconds!",color:"yellow"}]
title @s title {text:"YOU DIED!",color:"red"}
execute if score @s bw.rt matches ..0 run function bw:player/spawn
