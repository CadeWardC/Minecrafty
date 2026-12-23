execute if score #dug wl.v matches 1 run return 0
execute if block ~ ~ ~ #wl:walk_through run return 0
execute if block ~ ~ ~ #wl:unbreakable run return 0
execute if entity @s[tag=wl.bomber,tag=!wl.boomed] run return run function wl:mob/bomber_stuck
scoreboard players set #dug wl.v 1
execute align xyz positioned ~.5 ~.5 ~.5 run function wl:mob/hit_block
