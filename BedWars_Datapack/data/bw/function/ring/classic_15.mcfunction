$place template bw:$(theme)/middle_big -19 48 -20 none
$place template bw:$(theme)/island_red 11 52 102 180
summon marker 0.5 65 99.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t1"]}
summon marker 3.5 65 99.5 {Tags:["bw.ent","bw.chest"]}
summon marker 0.5 65 95.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t1"],Rotation:[180f,0f]}
summon marker 0.5 65 86.5 {Tags:["bw.ent","bw.home","bw.base","bw.t1"],data:{t:1,n:"Red",c:"red",w:"red",rgb:11546150,f:"north",hx:0,hz:-1}}
summon villager 6.5 65 96.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 6.5 65 96.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 6.5 67.3 96.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -5.5 65 96.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -5.5 65 96.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -5.5 67.3 96.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t1] bw.team 1
$place template bw:$(theme)/island_blue -26 52 94 180
summon marker -36.5 65 91.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t2"]}
summon marker -33.5 65 91.5 {Tags:["bw.ent","bw.chest"]}
summon marker -36.5 65 87.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t2"],Rotation:[180f,0f]}
summon marker -36.5 65 78.5 {Tags:["bw.ent","bw.home","bw.base","bw.t2"],data:{t:2,n:"Blue",c:"blue",w:"blue",rgb:3949738,f:"north",hx:0,hz:-1}}
summon villager -30.5 65 88.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -30.5 65 88.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -30.5 67.3 88.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -42.5 65 88.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -42.5 65 88.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -42.5 67.3 88.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t2] bw.team 2
$place template bw:$(theme)/island_lime -79 52 72 counterclockwise_90
summon marker -75.5 65 61.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t3"]}
summon marker -75.5 65 64.5 {Tags:["bw.ent","bw.chest"]}
summon marker -71.5 65 61.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t3"],Rotation:[270f,0f]}
summon marker -62.5 65 61.5 {Tags:["bw.ent","bw.home","bw.base","bw.t3"],data:{t:3,n:"Green",c:"green",w:"lime",rgb:8439583,f:"east",hx:1,hz:0}}
summon villager -72.5 65 67.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -72.5 65 67.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -72.5 67.3 67.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -72.5 65 55.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -72.5 65 55.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -72.5 67.3 55.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t3] bw.team 3
$place template bw:$(theme)/island_yellow -98 52 39 counterclockwise_90
summon marker -94.5 65 28.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t4"]}
summon marker -94.5 65 31.5 {Tags:["bw.ent","bw.chest"]}
summon marker -90.5 65 28.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t4"],Rotation:[270f,0f]}
summon marker -81.5 65 28.5 {Tags:["bw.ent","bw.home","bw.base","bw.t4"],data:{t:4,n:"Yellow",c:"yellow",w:"yellow",rgb:16701501,f:"east",hx:1,hz:0}}
summon villager -91.5 65 34.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -91.5 65 34.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -91.5 67.3 34.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -91.5 65 22.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -91.5 65 22.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -91.5 67.3 22.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t4] bw.team 4
$place template bw:$(theme)/island_light_blue -102 52 1 counterclockwise_90
summon marker -98.5 65 -9.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t5"]}
summon marker -98.5 65 -6.5 {Tags:["bw.ent","bw.chest"]}
summon marker -94.5 65 -9.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t5"],Rotation:[270f,0f]}
summon marker -85.5 65 -9.5 {Tags:["bw.ent","bw.home","bw.base","bw.t5"],data:{t:5,n:"Aqua",c:"aqua",w:"light_blue",rgb:3847130,f:"east",hx:1,hz:0}}
summon villager -95.5 65 -3.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -95.5 65 -3.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -95.5 67.3 -3.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -95.5 65 -15.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -95.5 65 -15.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -95.5 67.3 -15.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t5] bw.team 5
$place template bw:$(theme)/island_white -90 52 -34 counterclockwise_90
summon marker -86.5 65 -44.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t6"]}
summon marker -86.5 65 -41.5 {Tags:["bw.ent","bw.chest"]}
summon marker -82.5 65 -44.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t6"],Rotation:[270f,0f]}
summon marker -73.5 65 -44.5 {Tags:["bw.ent","bw.home","bw.base","bw.t6"],data:{t:6,n:"White",c:"white",w:"white",rgb:16383998,f:"east",hx:1,hz:0}}
summon villager -83.5 65 -38.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -83.5 65 -38.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -83.5 67.3 -38.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -83.5 65 -50.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -83.5 65 -50.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -83.5 67.3 -50.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t6] bw.team 6
$place template bw:$(theme)/island_pink -64 52 -85 none
summon marker -52.5 65 -81.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t7"]}
summon marker -55.5 65 -81.5 {Tags:["bw.ent","bw.chest"]}
summon marker -52.5 65 -77.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t7"],Rotation:[0f,0f]}
summon marker -52.5 65 -68.5 {Tags:["bw.ent","bw.home","bw.base","bw.t7"],data:{t:7,n:"Pink",c:"light_purple",w:"pink",rgb:15961002,f:"south",hx:0,hz:1}}
summon villager -58.5 65 -78.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -58.5 65 -78.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -58.5 67.3 -78.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -46.5 65 -78.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -46.5 65 -78.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -46.5 67.3 -78.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t7] bw.team 7
$place template bw:$(theme)/island_gray -30 52 -100 none
summon marker -18.5 65 -96.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t8"]}
summon marker -21.5 65 -96.5 {Tags:["bw.ent","bw.chest"]}
summon marker -18.5 65 -92.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t8"],Rotation:[0f,0f]}
summon marker -18.5 65 -83.5 {Tags:["bw.ent","bw.home","bw.base","bw.t8"],data:{t:8,n:"Gray",c:"dark_gray",w:"gray",rgb:4673362,f:"south",hx:0,hz:1}}
summon villager -24.5 65 -93.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -24.5 65 -93.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -24.5 67.3 -93.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -12.5 65 -93.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -12.5 65 -93.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -12.5 67.3 -93.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t8] bw.team 8
$place template bw:$(theme)/island_orange 8 52 -100 none
summon marker 19.5 65 -96.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t9"]}
summon marker 16.5 65 -96.5 {Tags:["bw.ent","bw.chest"]}
summon marker 19.5 65 -92.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t9"],Rotation:[0f,0f]}
summon marker 19.5 65 -83.5 {Tags:["bw.ent","bw.home","bw.base","bw.t9"],data:{t:9,n:"Orange",c:"gold",w:"orange",rgb:16351261,f:"south",hx:0,hz:1}}
summon villager 13.5 65 -93.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 13.5 65 -93.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 13.5 67.3 -93.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 25.5 65 -93.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 25.5 65 -93.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 25.5 67.3 -93.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t9] bw.team 9
$place template bw:$(theme)/island_purple 42 52 -85 none
summon marker 53.5 65 -81.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t10"]}
summon marker 50.5 65 -81.5 {Tags:["bw.ent","bw.chest"]}
summon marker 53.5 65 -77.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t10"],Rotation:[0f,0f]}
summon marker 53.5 65 -68.5 {Tags:["bw.ent","bw.home","bw.base","bw.t10"],data:{t:10,n:"Purple",c:"dark_purple",w:"purple",rgb:8991416,f:"south",hx:0,hz:1}}
summon villager 47.5 65 -78.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 47.5 65 -78.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 47.5 67.3 -78.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 59.5 65 -78.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 59.5 65 -78.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 59.5 67.3 -78.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t10] bw.team 10
$place template bw:$(theme)/island_green 90 52 -57 clockwise_90
summon marker 87.5 65 -45.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t11"]}
summon marker 87.5 65 -48.5 {Tags:["bw.ent","bw.chest"]}
summon marker 83.5 65 -45.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t11"],Rotation:[90f,0f]}
summon marker 74.5 65 -45.5 {Tags:["bw.ent","bw.home","bw.base","bw.t11"],data:{t:11,n:"Forest",c:"dark_green",w:"green",rgb:6192150,f:"west",hx:-1,hz:0}}
summon villager 84.5 65 -51.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 84.5 65 -51.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 84.5 67.3 -51.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 84.5 65 -39.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 84.5 65 -39.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 84.5 67.3 -39.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t11] bw.team 11
$place template bw:$(theme)/island_cyan 102 52 -21 clockwise_90
summon marker 99.5 65 -9.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t12"]}
summon marker 99.5 65 -12.5 {Tags:["bw.ent","bw.chest"]}
summon marker 95.5 65 -9.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t12"],Rotation:[90f,0f]}
summon marker 86.5 65 -9.5 {Tags:["bw.ent","bw.home","bw.base","bw.t12"],data:{t:12,n:"Cyan",c:"dark_aqua",w:"cyan",rgb:1481884,f:"west",hx:-1,hz:0}}
summon villager 96.5 65 -15.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 96.5 65 -15.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 96.5 67.3 -15.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 96.5 65 -3.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 96.5 65 -3.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 96.5 67.3 -3.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t12] bw.team 12
$place template bw:$(theme)/island_brown 98 52 17 clockwise_90
summon marker 95.5 65 28.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t13"]}
summon marker 95.5 65 25.5 {Tags:["bw.ent","bw.chest"]}
summon marker 91.5 65 28.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t13"],Rotation:[90f,0f]}
summon marker 82.5 65 28.5 {Tags:["bw.ent","bw.home","bw.base","bw.t13"],data:{t:13,n:"Brown",c:"dark_red",w:"brown",rgb:8606770,f:"west",hx:-1,hz:0}}
summon villager 92.5 65 22.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 92.5 65 22.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 92.5 67.3 22.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 92.5 65 34.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 92.5 65 34.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 92.5 67.3 34.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t13] bw.team 13
$place template bw:$(theme)/island_light_gray 79 52 50 clockwise_90
summon marker 76.5 65 61.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t14"]}
summon marker 76.5 65 58.5 {Tags:["bw.ent","bw.chest"]}
summon marker 72.5 65 61.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t14"],Rotation:[90f,0f]}
summon marker 63.5 65 61.5 {Tags:["bw.ent","bw.home","bw.base","bw.t14"],data:{t:14,n:"Silver",c:"gray",w:"light_gray",rgb:10329495,f:"west",hx:-1,hz:0}}
summon villager 73.5 65 55.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 73.5 65 55.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 73.5 67.3 55.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 73.5 65 67.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 73.5 65 67.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 73.5 67.3 67.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t14] bw.team 14
$place template bw:$(theme)/island_magenta 48 52 94 180
summon marker 37.5 65 91.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t15"]}
summon marker 40.5 65 91.5 {Tags:["bw.ent","bw.chest"]}
summon marker 37.5 65 87.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t15"],Rotation:[180f,0f]}
summon marker 37.5 65 78.5 {Tags:["bw.ent","bw.home","bw.base","bw.t15"],data:{t:15,n:"Magenta",c:"light_purple",w:"magenta",rgb:13061821,f:"north",hx:0,hz:-1}}
summon villager 43.5 65 88.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 43.5 65 88.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 43.5 67.3 88.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 31.5 65 88.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 31.5 65 88.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 31.5 67.3 88.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t15] bw.team 15
$place template bw:$(theme)/diamond -17 56 50 none
$place template bw:$(theme)/diamond -53 56 23 none
$place template bw:$(theme)/diamond -58 56 -22 none
$place template bw:$(theme)/diamond -28 56 -56 none
$place template bw:$(theme)/diamond 18 56 -56 none
$place template bw:$(theme)/diamond 48 56 -22 none
$place template bw:$(theme)/diamond 43 56 23 none
$place template bw:$(theme)/diamond 7 56 50 none
summon marker -11.5 65 55.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -11.5 68 55.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -11.5 68.9 55.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -47.5 65 28.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -47.5 68 28.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -47.5 68.9 28.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -52.5 65 -16.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -52.5 68 -16.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -52.5 68.9 -16.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -22.5 65 -50.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -22.5 68 -50.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -22.5 68.9 -50.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 23.5 65 -50.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 23.5 68 -50.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 23.5 68.9 -50.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 53.5 65 -16.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 53.5 68 -16.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 53.5 68.9 -16.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 48.5 65 28.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 48.5 68 28.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 48.5 68.9 28.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 12.5 65 55.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 12.5 68 55.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 12.5 68.9 55.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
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
