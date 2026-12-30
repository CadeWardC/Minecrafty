tag @s add wl.sorts
scoreboard players set @s wl.s0 0
scoreboard players set @s wl.s1 0
scoreboard players set @s wl.s2 0
scoreboard players set @s wl.s3 0
# its shape turned round, so that its north is the real one
rotate @s 180 0
summon minecraft:marker ~ ~ ~ {Tags:["wl.sf"],data:{f:[]}}
function wl:sort/look
