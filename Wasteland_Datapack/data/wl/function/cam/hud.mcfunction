scoreboard players set #n wl.v 0
scoreboard players set #i wl.v 0
execute at @e[type=minecraft:mannequin,tag=wl.my,limit=1] as @e[type=minecraft:item_display,tag=wl.d_camera,tag=wl.on,distance=..64] if score @s wl.net = #net wl.v run scoreboard players add #n wl.v 1
execute at @e[type=minecraft:mannequin,tag=wl.my,limit=1] as @e[type=minecraft:item_display,tag=wl.d_camera,tag=wl.on,distance=..64] if score @s wl.net = #net wl.v if score @s wl.id <= #cur wl.v run scoreboard players add #i wl.v 1
title @s actionbar ["",{"text": "REC ", "color": "red"},{"text": "Camera ", "color": "gray"},{score:{name:"#i",objective:"wl.v"},color:"white"},{"text": " of ", "color": "gray"},{score:{name:"#n",objective:"wl.v"},color:"white"},{"text": "   ", "color": "gray"},{"text": "A D", "color": "yellow"},{"text": " switch   ", "color": "gray"},{"text": "Sneak", "color": "yellow"},{"text": " stop", "color": "gray"}]
