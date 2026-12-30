execute store result storage wl:sort it.count int 1 run scoreboard players get #many wl.v
scoreboard players set #a wl.v 0
execute if items block ~ ~ ~ container.* * store result score #a wl.v if items block ~ ~ ~ container.* *
function wl:sort/put with storage wl:sort it
scoreboard players set #b wl.v 0
execute if items block ~ ~ ~ container.* * store result score #b wl.v if items block ~ ~ ~ container.* *
scoreboard players operation #many wl.v += #a wl.v
scoreboard players operation #many wl.v -= #b wl.v
