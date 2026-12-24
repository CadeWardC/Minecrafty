function wl:mob/unaware
execute if score #unaware wl.v matches 0 run return 0
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= @a[tag=wl.me,limit=1] wl.stealth
scoreboard players operation #m wl.v *= #dealt wl.v
execute store result storage wl:skill a.n double .0001 run scoreboard players get #m wl.v
execute if score #m wl.v matches 1.. run function wl:skill/stab_more with storage wl:skill a
execute as @a[tag=wl.me,limit=1] run function wl:skill/ambushed
