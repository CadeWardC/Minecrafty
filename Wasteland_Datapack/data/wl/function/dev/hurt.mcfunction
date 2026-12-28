execute if entity @s[tag=wl.d_vault_lock] run return 0
execute if entity @s[tag=wl.d_grid] run return 0
execute if entity @s[tag=wl.d_keypad] run return 0
execute if entity @s[tag=wl.d_oil_pump] run return 0
scoreboard players operation @s wl.hp -= #pow wl.v
function wl:dev/check
