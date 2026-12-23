# The marker rides the fireball. When its ride is gone, the fireball hit something.
scoreboard players remove @s bw.fuse 1
execute if score @s bw.fuse matches ..0 on vehicle run kill @s
execute if score @s bw.fuse matches ..0 run return run kill @s
scoreboard players set #r bw.v 0
execute on vehicle run scoreboard players set #r bw.v 1
execute if score #r bw.v matches 1 run return 0
scoreboard players operation #oid bw.v = @s bw.id
function bw:fx/boom1
kill @s
