execute if entity @s[tag=bw.in] unless score @s bw.state matches 0 run return run tellraw @s {text:"You are already in the match.",color:"red"}
execute store result score #n bw.v run clear @s * 0
execute if score #n bw.v matches 1.. run return run tellraw @s ["",{text:"Careful: Bed Wars deletes everything you carry when a match starts. ",color:"red"},{text:"[Join anyway]",color:"yellow",bold:true,click_event:{action:"run_command",command:"trigger bw.menu set 4"}}]
function bw:menu/join_now
