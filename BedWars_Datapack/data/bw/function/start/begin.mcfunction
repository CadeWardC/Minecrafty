execute unless score #state bw.v matches 0 run return run tellraw @s {text:"A match is already running. Reset it first.",color:"red"}
execute store result score #p bw.v if entity @a[tag=bw.in]
execute if score #p bw.v matches 0 run return run tellraw @s {text:"Nobody is in the lobby. Join first.",color:"red"}
scoreboard players set #state bw.v 1
scoreboard players add #gid bw.v 1
# Islands = players / team size, rounded up, between 2 and 16
scoreboard players operation #ts bw.v = #size bw.v
execute if score #p bw.v matches 17.. if score #ts bw.v matches 1 run scoreboard players set #ts bw.v 2
execute if score #p bw.v matches 33.. if score #ts bw.v matches ..2 run scoreboard players set #ts bw.v 3
execute if score #p bw.v matches 49.. if score #ts bw.v matches ..3 run scoreboard players set #ts bw.v 4
execute if score #p bw.v matches 65.. run scoreboard players set #ts bw.v 100
scoreboard players operation #n bw.v = #p bw.v
scoreboard players operation #n bw.v += #ts bw.v
scoreboard players remove #n bw.v 1
scoreboard players operation #n bw.v /= #ts bw.v
execute if score #n bw.v matches ..1 run scoreboard players set #n bw.v 2
execute if score #n bw.v matches 17.. run scoreboard players set #n bw.v 16
execute if score #p bw.v matches 65.. run scoreboard players set #n bw.v 16
scoreboard players set #solo bw.v 0
execute if score #p bw.v matches 1 run scoreboard players set #solo bw.v 1
scoreboard players set #big bw.v 0
execute if score #ts bw.v matches 3.. run scoreboard players set #big bw.v 1
data modify storage bw:cfg theme set from storage bw:cfg pick
execute store result score #r bw.v run random value 0..4
execute if data storage bw:cfg {pick:"random"} if score #r bw.v matches 0 run data modify storage bw:cfg theme set value "sakura"
execute if data storage bw:cfg {pick:"random"} if score #r bw.v matches 1 run data modify storage bw:cfg theme set value "frost"
execute if data storage bw:cfg {pick:"random"} if score #r bw.v matches 2 run data modify storage bw:cfg theme set value "inferno"
execute if data storage bw:cfg {pick:"random"} if score #r bw.v matches 3 run data modify storage bw:cfg theme set value "desert"
execute if data storage bw:cfg {pick:"random"} if score #r bw.v matches 4 run data modify storage bw:cfg theme set value "lagoon"
data modify storage bw:cfg lay set from storage bw:cfg lpick
execute store result score #r bw.v run random value 0..4
execute if data storage bw:cfg {lpick:"random"} if score #r bw.v matches 0 run data modify storage bw:cfg lay set value "classic"
execute if data storage bw:cfg {lpick:"random"} if score #r bw.v matches 1 run data modify storage bw:cfg lay set value "path"
execute if data storage bw:cfg {lpick:"random"} if score #r bw.v matches 2 run data modify storage bw:cfg lay set value "rush"
execute if data storage bw:cfg {lpick:"random"} if score #r bw.v matches 3 run data modify storage bw:cfg lay set value "neighbors"
execute if data storage bw:cfg {lpick:"random"} if score #r bw.v matches 4 run data modify storage bw:cfg lay set value "far"
execute if data storage bw:cfg {lay:"classic"} run data modify storage bw:tmp an.l set value "Classic"
execute if data storage bw:cfg {lay:"path"} run data modify storage bw:tmp an.l set value "Diamond Path"
execute if data storage bw:cfg {lay:"rush"} run data modify storage bw:tmp an.l set value "Rush"
execute if data storage bw:cfg {lay:"neighbors"} run data modify storage bw:tmp an.l set value "Neighbors"
execute if data storage bw:cfg {lay:"far"} run data modify storage bw:tmp an.l set value "Far Apart"
execute if data storage bw:cfg {theme:"sakura"} run data modify storage bw:tmp an.m set value "Sakura"
execute if data storage bw:cfg {theme:"frost"} run data modify storage bw:tmp an.m set value "Frost"
execute if data storage bw:cfg {theme:"inferno"} run data modify storage bw:tmp an.m set value "Inferno"
execute if data storage bw:cfg {theme:"desert"} run data modify storage bw:tmp an.m set value "Desert"
execute if data storage bw:cfg {theme:"lagoon"} run data modify storage bw:tmp an.m set value "Lagoon"
execute store result storage bw:cfg n int 1 run scoreboard players get #n bw.v
function bw:start/announce with storage bw:tmp an
tellraw @a[tag=bw.in] ["",{text:"Building ",color:"gray"},{score:{name:"#n",objective:"bw.v"},color:"yellow"},{text:" islands for ",color:"gray"},{score:{name:"#p",objective:"bw.v"},color:"yellow"},{text:" player(s)...",color:"gray"}]
execute if score #solo bw.v matches 1 run tellraw @a[tag=bw.in] {text:"Solo practice: the match will not end by itself.",color:"yellow"}
execute in bw:arena run forceload add -128 -128 127 127
schedule function bw:start/wait 10t
