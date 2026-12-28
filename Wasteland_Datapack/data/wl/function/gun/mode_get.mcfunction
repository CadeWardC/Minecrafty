scoreboard players set #mode wl.v 0
execute if data storage wl:gun h{id:"smg"} if score @s wl.m_smg matches 1.. run scoreboard players operation #mode wl.v = @s wl.m_smg
execute if data storage wl:gun h{id:"rifle"} if score @s wl.m_rifle matches 1.. run scoreboard players operation #mode wl.v = @s wl.m_rifle
execute if data storage wl:gun h{id:"lmg"} if score @s wl.m_lmg matches 1.. run scoreboard players operation #mode wl.v = @s wl.m_lmg
