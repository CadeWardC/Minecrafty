execute as @e[type=marker,tag=bw.base,scores={bw.bed=1}] at @s run function bw:bed/gone with entity @s data
title @a[tag=bw.in] times 5 50 10
title @a[tag=bw.in] subtitle {text:"Nobody respawns any more",color:"white"}
title @a[tag=bw.in] title {text:"ALL BEDS DESTROYED",color:"red",bold:true}
execute as @a[tag=bw.in] at @s run playsound entity.ender_dragon.growl master @s
