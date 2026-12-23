scoreboard players reset * bw.side
scoreboard players set ev bw.side 20
scoreboard players set b1 bw.side 19
scoreboard players set b2 bw.side 1
scoreboard players set ft bw.side 0
scoreboard players display name b1 bw.side ""
scoreboard players display name b2 bw.side ""
scoreboard players display name ft bw.side {text:"Bed Wars datapack",color:"dark_gray"}
data remove storage bw:side t
data modify storage bw:side t1 set value '""'
data modify storage bw:side t2 set value '""'
data modify storage bw:side t3 set value '""'
data modify storage bw:side t4 set value '""'
data modify storage bw:side t5 set value '""'
data modify storage bw:side t6 set value '""'
data modify storage bw:side t7 set value '""'
data modify storage bw:side t8 set value '""'
data modify storage bw:side t9 set value '""'
data modify storage bw:side t10 set value '""'
data modify storage bw:side t11 set value '""'
data modify storage bw:side t12 set value '""'
data modify storage bw:side t13 set value '""'
data modify storage bw:side t14 set value '""'
data modify storage bw:side t15 set value '""'
data modify storage bw:side t16 set value '""'
execute if score #n bw.v matches 1.. run scoreboard players set l1 bw.side 18
execute if score #n bw.v matches 2.. run scoreboard players set l2 bw.side 17
execute if score #n bw.v matches 3.. run scoreboard players set l3 bw.side 16
execute if score #n bw.v matches 4.. run scoreboard players set l4 bw.side 15
execute if score #n bw.v matches 5.. run scoreboard players set l5 bw.side 14
execute if score #n bw.v matches 6.. run scoreboard players set l6 bw.side 13
execute if score #n bw.v matches 7.. run scoreboard players set l7 bw.side 12
execute if score #n bw.v matches 8.. run scoreboard players set l8 bw.side 11
function bw:side/update
