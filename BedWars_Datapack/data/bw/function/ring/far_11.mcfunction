$place template bw:$(theme)/middle_big -19 48 -20 none
$place template bw:$(theme)/island_red 11 52 104 180
summon marker 0.5 65 101.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t1"]}
summon marker 3.5 65 101.5 {Tags:["bw.ent","bw.chest"]}
summon marker 0.5 65 97.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t1"],Rotation:[180f,0f]}
summon marker 0.5 65 88.5 {Tags:["bw.ent","bw.home","bw.base","bw.t1"],data:{t:1,n:"Red",c:"red",w:"red",rgb:11546150,f:"north",hx:0,hz:-1}}
summon villager 6.5 65 98.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 6.5 65 98.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 6.5 67.3 98.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -5.5 65 98.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -5.5 65 98.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -5.5 67.3 98.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t1] bw.team 1
$place template bw:$(theme)/island_blue -39 52 89 180
summon marker -49.5 65 86.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t2"]}
summon marker -46.5 65 86.5 {Tags:["bw.ent","bw.chest"]}
summon marker -49.5 65 82.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t2"],Rotation:[180f,0f]}
summon marker -49.5 65 73.5 {Tags:["bw.ent","bw.home","bw.base","bw.t2"],data:{t:2,n:"Blue",c:"blue",w:"blue",rgb:3949738,f:"north",hx:0,hz:-1}}
summon villager -43.5 65 83.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -43.5 65 83.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -43.5 67.3 83.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -55.5 65 83.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -55.5 65 83.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -55.5 67.3 83.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t2] bw.team 2
$place template bw:$(theme)/island_lime -95 52 49 counterclockwise_90
summon marker -91.5 65 38.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t3"]}
summon marker -91.5 65 41.5 {Tags:["bw.ent","bw.chest"]}
summon marker -87.5 65 38.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t3"],Rotation:[270f,0f]}
summon marker -78.5 65 38.5 {Tags:["bw.ent","bw.home","bw.base","bw.t3"],data:{t:3,n:"Green",c:"green",w:"lime",rgb:8439583,f:"east",hx:1,hz:0}}
summon villager -88.5 65 44.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -88.5 65 44.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -88.5 67.3 44.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -88.5 65 32.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -88.5 65 32.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -88.5 67.3 32.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t3] bw.team 3
$place template bw:$(theme)/island_yellow -103 52 -2 counterclockwise_90
summon marker -99.5 65 -12.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t4"]}
summon marker -99.5 65 -9.5 {Tags:["bw.ent","bw.chest"]}
summon marker -95.5 65 -12.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t4"],Rotation:[270f,0f]}
summon marker -86.5 65 -12.5 {Tags:["bw.ent","bw.home","bw.base","bw.t4"],data:{t:4,n:"Yellow",c:"yellow",w:"yellow",rgb:16701501,f:"east",hx:1,hz:0}}
summon villager -96.5 65 -6.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -96.5 65 -6.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -96.5 67.3 -6.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -96.5 65 -18.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -96.5 65 -18.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -96.5 67.3 -18.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t4] bw.team 4
$place template bw:$(theme)/island_light_blue -81 52 -50 counterclockwise_90
summon marker -77.5 65 -60.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t5"]}
summon marker -77.5 65 -57.5 {Tags:["bw.ent","bw.chest"]}
summon marker -73.5 65 -60.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t5"],Rotation:[270f,0f]}
summon marker -64.5 65 -60.5 {Tags:["bw.ent","bw.home","bw.base","bw.t5"],data:{t:5,n:"Aqua",c:"aqua",w:"light_blue",rgb:3847130,f:"east",hx:1,hz:0}}
summon villager -74.5 65 -54.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -74.5 65 -54.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -74.5 67.3 -54.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -74.5 65 -66.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -74.5 65 -66.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -74.5 67.3 -66.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t5] bw.team 5
$place template bw:$(theme)/island_white -37 52 -100 none
summon marker -25.5 65 -96.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t6"]}
summon marker -28.5 65 -96.5 {Tags:["bw.ent","bw.chest"]}
summon marker -25.5 65 -92.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t6"],Rotation:[0f,0f]}
summon marker -25.5 65 -83.5 {Tags:["bw.ent","bw.home","bw.base","bw.t6"],data:{t:6,n:"White",c:"white",w:"white",rgb:16383998,f:"south",hx:0,hz:1}}
summon villager -31.5 65 -93.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -31.5 65 -93.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -31.5 67.3 -93.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -19.5 65 -93.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -19.5 65 -93.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -19.5 67.3 -93.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t6] bw.team 6
$place template bw:$(theme)/island_pink 15 52 -100 none
summon marker 26.5 65 -96.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t7"]}
summon marker 23.5 65 -96.5 {Tags:["bw.ent","bw.chest"]}
summon marker 26.5 65 -92.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t7"],Rotation:[0f,0f]}
summon marker 26.5 65 -83.5 {Tags:["bw.ent","bw.home","bw.base","bw.t7"],data:{t:7,n:"Pink",c:"light_purple",w:"pink",rgb:15961002,f:"south",hx:0,hz:1}}
summon villager 20.5 65 -93.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 20.5 65 -93.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 20.5 67.3 -93.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 32.5 65 -93.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 32.5 65 -93.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 32.5 67.3 -93.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t7] bw.team 7
$place template bw:$(theme)/island_gray 81 52 -72 clockwise_90
summon marker 78.5 65 -60.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t8"]}
summon marker 78.5 65 -63.5 {Tags:["bw.ent","bw.chest"]}
summon marker 74.5 65 -60.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t8"],Rotation:[90f,0f]}
summon marker 65.5 65 -60.5 {Tags:["bw.ent","bw.home","bw.base","bw.t8"],data:{t:8,n:"Gray",c:"dark_gray",w:"gray",rgb:4673362,f:"west",hx:-1,hz:0}}
summon villager 75.5 65 -66.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 75.5 65 -66.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 75.5 67.3 -66.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 75.5 65 -54.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 75.5 65 -54.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 75.5 67.3 -54.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t8] bw.team 8
$place template bw:$(theme)/island_orange 103 52 -24 clockwise_90
summon marker 100.5 65 -12.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t9"]}
summon marker 100.5 65 -15.5 {Tags:["bw.ent","bw.chest"]}
summon marker 96.5 65 -12.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t9"],Rotation:[90f,0f]}
summon marker 87.5 65 -12.5 {Tags:["bw.ent","bw.home","bw.base","bw.t9"],data:{t:9,n:"Orange",c:"gold",w:"orange",rgb:16351261,f:"west",hx:-1,hz:0}}
summon villager 97.5 65 -18.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 97.5 65 -18.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 97.5 67.3 -18.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 97.5 65 -6.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 97.5 65 -6.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 97.5 67.3 -6.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t9] bw.team 9
$place template bw:$(theme)/island_purple 95 52 27 clockwise_90
summon marker 92.5 65 38.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t10"]}
summon marker 92.5 65 35.5 {Tags:["bw.ent","bw.chest"]}
summon marker 88.5 65 38.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t10"],Rotation:[90f,0f]}
summon marker 79.5 65 38.5 {Tags:["bw.ent","bw.home","bw.base","bw.t10"],data:{t:10,n:"Purple",c:"dark_purple",w:"purple",rgb:8991416,f:"west",hx:-1,hz:0}}
summon villager 89.5 65 32.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 89.5 65 32.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 89.5 67.3 32.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 89.5 65 44.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 89.5 65 44.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 89.5 67.3 44.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t10] bw.team 10
$place template bw:$(theme)/island_green 61 52 89 180
summon marker 50.5 65 86.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t11"]}
summon marker 53.5 65 86.5 {Tags:["bw.ent","bw.chest"]}
summon marker 50.5 65 82.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t11"],Rotation:[180f,0f]}
summon marker 50.5 65 73.5 {Tags:["bw.ent","bw.home","bw.base","bw.t11"],data:{t:11,n:"Forest",c:"dark_green",w:"green",rgb:6192150,f:"north",hx:0,hz:-1}}
summon villager 56.5 65 83.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 56.5 65 83.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 56.5 67.3 83.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 44.5 65 83.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 44.5 65 83.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 44.5 67.3 83.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t11] bw.team 11
$place template bw:$(theme)/diamond -19 56 41 none
$place template bw:$(theme)/diamond -53 56 2 none
$place template bw:$(theme)/diamond -31 56 -45 none
$place template bw:$(theme)/diamond 21 56 -45 none
$place template bw:$(theme)/diamond 43 56 2 none
$place template bw:$(theme)/diamond 9 56 41 none
summon marker -13.5 65 46.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -13.5 68 46.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -13.5 68.9 46.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -47.5 65 7.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -47.5 68 7.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -47.5 68.9 7.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -25.5 65 -39.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -25.5 68 -39.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -25.5 68.9 -39.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 26.5 65 -39.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 26.5 68 -39.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 26.5 68.9 -39.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 48.5 65 7.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 48.5 68 7.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 48.5 68.9 7.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 14.5 65 46.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 14.5 68 46.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 14.5 68.9 46.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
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
