$place template bw:$(theme)/middle_big -19 48 -20 none
$place template bw:$(theme)/island_red 11 52 73 180
summon marker 0.5 65 70.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t1"]}
summon marker 3.5 65 70.5 {Tags:["bw.ent","bw.chest"]}
summon marker 0.5 65 66.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t1"],Rotation:[180f,0f]}
summon marker 0.5 65 57.5 {Tags:["bw.ent","bw.home","bw.base","bw.t1"],data:{t:1,n:"Red",c:"red",w:"red",rgb:11546150,f:"north",hx:0,hz:-1}}
summon villager 6.5 65 67.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 6.5 65 67.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 6.5 67.3 67.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -5.5 65 67.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -5.5 65 67.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -5.5 67.3 67.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t1] bw.team 1
$place template bw:$(theme)/island_blue -59 52 50 counterclockwise_90
summon marker -55.5 65 39.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t2"]}
summon marker -55.5 65 42.5 {Tags:["bw.ent","bw.chest"]}
summon marker -51.5 65 39.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t2"],Rotation:[270f,0f]}
summon marker -42.5 65 39.5 {Tags:["bw.ent","bw.home","bw.base","bw.t2"],data:{t:2,n:"Blue",c:"blue",w:"blue",rgb:3949738,f:"east",hx:1,hz:0}}
summon villager -52.5 65 45.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -52.5 65 45.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -52.5 67.3 45.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -52.5 65 33.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -52.5 65 33.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -52.5 67.3 33.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t2] bw.team 2
$place template bw:$(theme)/island_lime -71 52 -3 counterclockwise_90
summon marker -67.5 65 -13.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t3"]}
summon marker -67.5 65 -10.5 {Tags:["bw.ent","bw.chest"]}
summon marker -63.5 65 -13.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t3"],Rotation:[270f,0f]}
summon marker -54.5 65 -13.5 {Tags:["bw.ent","bw.home","bw.base","bw.t3"],data:{t:3,n:"Green",c:"green",w:"lime",rgb:8439583,f:"east",hx:1,hz:0}}
summon villager -64.5 65 -7.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -64.5 65 -7.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -64.5 67.3 -7.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -64.5 65 -19.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -64.5 65 -19.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -64.5 67.3 -19.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t3] bw.team 3
$place template bw:$(theme)/island_yellow -38 52 -67 none
summon marker -26.5 65 -63.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t4"]}
summon marker -29.5 65 -63.5 {Tags:["bw.ent","bw.chest"]}
summon marker -26.5 65 -59.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t4"],Rotation:[0f,0f]}
summon marker -26.5 65 -50.5 {Tags:["bw.ent","bw.home","bw.base","bw.t4"],data:{t:4,n:"Yellow",c:"yellow",w:"yellow",rgb:16701501,f:"south",hx:0,hz:1}}
summon villager -32.5 65 -60.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -32.5 65 -60.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -32.5 67.3 -60.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -20.5 65 -60.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -20.5 65 -60.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -20.5 67.3 -60.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t4] bw.team 4
$place template bw:$(theme)/island_light_blue 16 52 -67 none
summon marker 27.5 65 -63.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t5"]}
summon marker 24.5 65 -63.5 {Tags:["bw.ent","bw.chest"]}
summon marker 27.5 65 -59.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t5"],Rotation:[0f,0f]}
summon marker 27.5 65 -50.5 {Tags:["bw.ent","bw.home","bw.base","bw.t5"],data:{t:5,n:"Aqua",c:"aqua",w:"light_blue",rgb:3847130,f:"south",hx:0,hz:1}}
summon villager 21.5 65 -60.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 21.5 65 -60.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 21.5 67.3 -60.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 33.5 65 -60.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 33.5 65 -60.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 33.5 67.3 -60.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t5] bw.team 5
$place template bw:$(theme)/island_white 71 52 -25 clockwise_90
summon marker 68.5 65 -13.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t6"]}
summon marker 68.5 65 -16.5 {Tags:["bw.ent","bw.chest"]}
summon marker 64.5 65 -13.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t6"],Rotation:[90f,0f]}
summon marker 55.5 65 -13.5 {Tags:["bw.ent","bw.home","bw.base","bw.t6"],data:{t:6,n:"White",c:"white",w:"white",rgb:16383998,f:"west",hx:-1,hz:0}}
summon villager 65.5 65 -19.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 65.5 65 -19.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 65.5 67.3 -19.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 65.5 65 -7.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 65.5 65 -7.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 65.5 67.3 -7.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t6] bw.team 6
$place template bw:$(theme)/island_pink 59 52 28 clockwise_90
summon marker 56.5 65 39.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t7"]}
summon marker 56.5 65 36.5 {Tags:["bw.ent","bw.chest"]}
summon marker 52.5 65 39.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t7"],Rotation:[90f,0f]}
summon marker 43.5 65 39.5 {Tags:["bw.ent","bw.home","bw.base","bw.t7"],data:{t:7,n:"Pink",c:"light_purple",w:"pink",rgb:15961002,f:"west",hx:-1,hz:0}}
summon villager 53.5 65 33.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 53.5 65 33.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 53.5 67.3 33.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 53.5 65 45.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 53.5 65 45.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 53.5 67.3 45.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t7] bw.team 7
$place template bw:$(theme)/diamond -24 56 34 none
$place template bw:$(theme)/diamond -39 56 -32 none
$place template bw:$(theme)/diamond 29 56 -32 none
$place template bw:$(theme)/diamond 14 56 34 none
summon marker -18.5 65 39.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -18.5 68 39.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -18.5 68.9 39.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -33.5 65 -26.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -33.5 68 -26.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -33.5 68.9 -26.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 34.5 65 -26.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 34.5 68 -26.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 34.5 68.9 -26.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 19.5 65 39.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 19.5 68 39.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 19.5 68.9 39.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 14.5 65 0.5 {Tags:["bw.ent","bw.egen","bw.rgen"]}
summon item_display 14.5 68 0.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:emerald_block",count:1},teleport_duration:2}
summon text_display 14.5 68.9 0.5 {Tags:["bw.ent","bw.etxt"],billboard:"center",text:{text:"Emerald",color:"green"}}
summon marker -13.5 65 0.5 {Tags:["bw.ent","bw.egen","bw.rgen"]}
summon item_display -13.5 68 0.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:emerald_block",count:1},teleport_duration:2}
summon text_display -13.5 68.9 0.5 {Tags:["bw.ent","bw.etxt"],billboard:"center",text:{text:"Emerald",color:"green"}}
summon marker 0.5 65 14.5 {Tags:["bw.ent","bw.egen","bw.rgen"]}
summon item_display 0.5 68 14.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:emerald_block",count:1},teleport_duration:2}
summon text_display 0.5 68.9 14.5 {Tags:["bw.ent","bw.etxt"],billboard:"center",text:{text:"Emerald",color:"green"}}
summon marker 0.5 65 -13.5 {Tags:["bw.ent","bw.egen","bw.rgen"]}
summon item_display 0.5 68 -13.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:emerald_block",count:1},teleport_duration:2}
summon text_display 0.5 68.9 -13.5 {Tags:["bw.ent","bw.etxt"],billboard:"center",text:{text:"Emerald",color:"green"}}
