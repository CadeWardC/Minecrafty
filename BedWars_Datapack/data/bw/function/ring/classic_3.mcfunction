$place template bw:$(theme)/middle_small -15 49 -16 none
$place template bw:$(theme)/island_red 11 52 67 180
summon marker 0.5 65 64.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t1"]}
summon marker 3.5 65 64.5 {Tags:["bw.ent","bw.chest"]}
summon marker 0.5 65 60.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t1"],Rotation:[180f,0f]}
summon marker 0.5 65 51.5 {Tags:["bw.ent","bw.home","bw.base","bw.t1"],data:{t:1,n:"Red",c:"red",w:"red",rgb:11546150,f:"north",hx:0,hz:-1}}
summon villager 6.5 65 61.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 6.5 65 61.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 6.5 67.3 61.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -5.5 65 61.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -5.5 65 61.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -5.5 67.3 61.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t1] bw.team 1
$place template bw:$(theme)/island_blue -59 52 -17 counterclockwise_90
summon marker -55.5 65 -27.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t2"]}
summon marker -55.5 65 -24.5 {Tags:["bw.ent","bw.chest"]}
summon marker -51.5 65 -27.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t2"],Rotation:[270f,0f]}
summon marker -42.5 65 -27.5 {Tags:["bw.ent","bw.home","bw.base","bw.t2"],data:{t:2,n:"Blue",c:"blue",w:"blue",rgb:3949738,f:"east",hx:1,hz:0}}
summon villager -52.5 65 -21.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -52.5 65 -21.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -52.5 67.3 -21.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -52.5 65 -33.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -52.5 65 -33.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -52.5 67.3 -33.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t2] bw.team 2
$place template bw:$(theme)/island_lime 59 52 -39 clockwise_90
summon marker 56.5 65 -27.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t3"]}
summon marker 56.5 65 -30.5 {Tags:["bw.ent","bw.chest"]}
summon marker 52.5 65 -27.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t3"],Rotation:[90f,0f]}
summon marker 43.5 65 -27.5 {Tags:["bw.ent","bw.home","bw.base","bw.t3"],data:{t:3,n:"Green",c:"green",w:"lime",rgb:8439583,f:"west",hx:-1,hz:0}}
summon villager 53.5 65 -33.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 53.5 65 -33.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 53.5 67.3 -33.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 53.5 65 -21.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 53.5 65 -21.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 53.5 67.3 -21.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t3] bw.team 3
$place template bw:$(theme)/diamond -39 56 15 none
$place template bw:$(theme)/diamond -5 56 -44 none
$place template bw:$(theme)/diamond 29 56 15 none
summon marker -33.5 65 20.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -33.5 68 20.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -33.5 68.9 20.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 0.5 65 -38.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 0.5 68 -38.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 0.5 68.9 -38.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 34.5 65 20.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 34.5 68 20.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 34.5 68.9 20.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 11.5 65 0.5 {Tags:["bw.ent","bw.egen","bw.rgen"]}
summon item_display 11.5 68 0.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:emerald_block",count:1},teleport_duration:2}
summon text_display 11.5 68.9 0.5 {Tags:["bw.ent","bw.etxt"],billboard:"center",text:{text:"Emerald",color:"green"}}
summon marker -10.5 65 0.5 {Tags:["bw.ent","bw.egen","bw.rgen"]}
summon item_display -10.5 68 0.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:emerald_block",count:1},teleport_duration:2}
summon text_display -10.5 68.9 0.5 {Tags:["bw.ent","bw.etxt"],billboard:"center",text:{text:"Emerald",color:"green"}}
