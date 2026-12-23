scoreboard players remove @s wl.show 1
execute if score @s wl.show matches 0 run return run scoreboard players set @s wl.got 0
execute unless score @s wl.show matches 30 run return 0
execute if score @s wl.on matches 1 run return 0
data modify storage wl:skill t.pad set value ""
function wl:skill/line
title @s actionbar {"storage":"wl:skill","nbt":"tail","interpret":true}
