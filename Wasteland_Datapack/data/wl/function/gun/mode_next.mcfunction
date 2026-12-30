# the gun fires another way. It stays up at the eyes, or gets there
execute unless score @s wl.rl matches 1.. run scoreboard players set @s wl.eye 1
scoreboard players set @s wl.auto 0
function wl:gun/mode_get
scoreboard players add #mode wl.v 1
execute if score #mode wl.v matches 3.. run scoreboard players set #mode wl.v 0
execute if data storage wl:gun h{id:"smg"} run scoreboard players operation @s wl.m_smg = #mode wl.v
execute if data storage wl:gun h{id:"rifle"} run scoreboard players operation @s wl.m_rifle = #mode wl.v
execute if data storage wl:gun h{id:"lmg"} run scoreboard players operation @s wl.m_lmg = #mode wl.v
execute at @s run playsound wl:dry player @s ~ ~ ~ .7 1.3
function wl:gun/hud
