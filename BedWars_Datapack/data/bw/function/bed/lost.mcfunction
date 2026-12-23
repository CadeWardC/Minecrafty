title @s times 5 50 10
title @s subtitle {text:"You will no longer respawn!",color:"white"}
title @s title {text:"BED DESTROYED!",color:"red",bold:true}
execute at @s run playsound entity.wither.death master @s ~ ~ ~ 0.6 1
