scoreboard players set @s bw.dead 1
scoreboard players set @s bw.bed 0
$setblock ~$(hx) ~ ~$(hz) air strict
setblock ~ ~ ~ air strict
$tellraw @a[tag=bw.in] ["",{text:"\nTEAM ELIMINATED > ",bold:true},{text:"$(n) Team",color:"$(c)"},{text:" is out!\n",color:"red"}]
