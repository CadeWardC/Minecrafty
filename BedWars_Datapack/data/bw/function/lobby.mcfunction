# Entry point for the operator: opens the lobby, brings every player on the server in and makes you the host
execute unless entity @s[type=player] run tag @a remove bw.host
tag @s add bw.host
execute as @a[tag=!bw.in] store result score @s bw.page run clear @s * 0
tellraw @a[tag=!bw.in,scores={bw.page=1..}] ["",{text:"Careful: Bed Wars deletes everything you carry when a match starts. ",color:"red"},{text:"[Leave and keep my items]",color:"yellow",bold:true,click_event:{action:"run_command",command:"trigger bw.menu set 5"}}]
tag @a[tag=!bw.in] add bw.join
tag @a[tag=bw.in,scores={bw.state=0}] add bw.join
function bw:lobby_build
tellraw @s ["",{text:"Everyone is being brought to the lobby. You are the Bed Wars host. ",color:"green"},{text:"[Open menu]",color:"yellow",click_event:{action:"run_command",command:"trigger bw.menu set 1"}}]
