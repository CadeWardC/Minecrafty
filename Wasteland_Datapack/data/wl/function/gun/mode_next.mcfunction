# aim and fire at once while sneaking: the gun fires another way, and is where it was before
scoreboard players operation @s wl.eye = @s wl.was
scoreboard players set @s wl.tap 0
scoreboard players set @s wl.shot 0
scoreboard players set @s wl.auto 0
function wl:gun/mode_get
scoreboard players add #mode wl.v 1
execute if score #mode wl.v matches 3.. run scoreboard players set #mode wl.v 0
execute if data storage wl:gun h{id:"smg"} run scoreboard players operation @s wl.m_smg = #mode wl.v
execute if data storage wl:gun h{id:"rifle"} run scoreboard players operation @s wl.m_rifle = #mode wl.v
execute if data storage wl:gun h{id:"lmg"} run scoreboard players operation @s wl.m_lmg = #mode wl.v
execute at @s run playsound wl:dry player @s ~ ~ ~ .7 1.3
function wl:gun/hud
