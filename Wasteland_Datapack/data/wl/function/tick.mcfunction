scoreboard players enable @a wl.use
execute as @a[scores={wl.use=900..949}] at @s run function wl:boss/click
execute as @a[scores={wl.use=200..899}] at @s run function wl:trade/click
execute as @a[scores={wl.use=1..}] at @s run function wl:bench/click
function wl:gun/tick
function wl:gun/slow_tick
function wl:undead/tick
function wl:foe/tick
function wl:power/tick
function wl:belt/tick
function wl:gw/tick
function wl:car/tick
execute as @e[type=marker,tag=wl.place] at @s align xyz positioned ~.5 ~ ~.5 run function wl:bench/place
execute as @e[type=interaction,tag=wl.bench] at @s run function wl:bench/tick
scoreboard players add #bench wl.v 1
execute if score #bench wl.v matches 20.. run function wl:bench/slow
function wl:skill/tick
function wl:world/tick
function wl:raid/tick
function wl:nuke/tick
function wl:gad/tick
