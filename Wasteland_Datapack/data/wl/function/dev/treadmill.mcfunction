execute if entity @e[type=#wl:diggers,tag=wl.z,tag=!wl.tank,tag=wl.tread,distance=..1.4,limit=1,sort=nearest] run return run function wl:power/hold
execute if entity @s[tag=wl.on] run scoreboard players set #dirty wl.v 1
function wl:power/off
execute positioned ~ ~-.1 ~ as @e[type=#wl:diggers,tag=wl.z,tag=!wl.tank,tag=!wl.tread,distance=..0.95,limit=1,sort=nearest] if data entity @s {DeathTime:0s} run function wl:power/caught
execute unless entity @e[type=#wl:diggers,tag=wl.z,tag=!wl.tank,tag=wl.tread,distance=..1.4,limit=1,sort=nearest] run return 0
scoreboard players set @s wl.tank 600
function wl:power/on
function wl:power/hold
