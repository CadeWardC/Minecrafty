$place template bw:$(theme)/middle_big -19 48 -20 none
$place template bw:$(theme)/island_red 11 52 100 180
summon marker 0.5 65 97.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t1"]}
summon marker 3.5 65 97.5 {Tags:["bw.ent","bw.chest"]}
summon marker 0.5 65 93.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t1"],Rotation:[180f,0f]}
summon marker 0.5 65 84.5 {Tags:["bw.ent","bw.home","bw.base","bw.t1"],data:{t:1,n:"Red",c:"red",w:"red",rgb:11546150,f:"north",hx:0,hz:-1}}
summon villager 6.5 65 94.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 6.5 65 94.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 6.5 67.3 94.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -5.5 65 94.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -5.5 65 94.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -5.5 67.3 94.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t1] bw.team 1
$place template bw:$(theme)/island_blue -27 52 91 180
summon marker -37.5 65 88.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t2"]}
summon marker -34.5 65 88.5 {Tags:["bw.ent","bw.chest"]}
summon marker -37.5 65 84.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t2"],Rotation:[180f,0f]}
summon marker -37.5 65 75.5 {Tags:["bw.ent","bw.home","bw.base","bw.t2"],data:{t:2,n:"Blue",c:"blue",w:"blue",rgb:3949738,f:"north",hx:0,hz:-1}}
summon villager -31.5 65 85.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -31.5 65 85.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -31.5 67.3 85.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -43.5 65 85.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -43.5 65 85.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -43.5 67.3 85.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t2] bw.team 2
$place template bw:$(theme)/island_lime -80 52 66 counterclockwise_90
summon marker -76.5 65 55.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t3"]}
summon marker -76.5 65 58.5 {Tags:["bw.ent","bw.chest"]}
summon marker -72.5 65 55.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t3"],Rotation:[270f,0f]}
summon marker -63.5 65 55.5 {Tags:["bw.ent","bw.home","bw.base","bw.t3"],data:{t:3,n:"Green",c:"green",w:"lime",rgb:8439583,f:"east",hx:1,hz:0}}
summon villager -73.5 65 61.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -73.5 65 61.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -73.5 67.3 61.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -73.5 65 49.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -73.5 65 49.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -73.5 67.3 49.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t3] bw.team 3
$place template bw:$(theme)/island_yellow -97 52 31 counterclockwise_90
summon marker -93.5 65 20.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t4"]}
summon marker -93.5 65 23.5 {Tags:["bw.ent","bw.chest"]}
summon marker -89.5 65 20.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t4"],Rotation:[270f,0f]}
summon marker -80.5 65 20.5 {Tags:["bw.ent","bw.home","bw.base","bw.t4"],data:{t:4,n:"Yellow",c:"yellow",w:"yellow",rgb:16701501,f:"east",hx:1,hz:0}}
summon villager -90.5 65 26.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -90.5 65 26.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -90.5 67.3 26.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -90.5 65 14.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -90.5 65 14.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -90.5 67.3 14.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t4] bw.team 4
$place template bw:$(theme)/island_light_blue -97 52 -9 counterclockwise_90
summon marker -93.5 65 -19.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t5"]}
summon marker -93.5 65 -16.5 {Tags:["bw.ent","bw.chest"]}
summon marker -89.5 65 -19.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t5"],Rotation:[270f,0f]}
summon marker -80.5 65 -19.5 {Tags:["bw.ent","bw.home","bw.base","bw.t5"],data:{t:5,n:"Aqua",c:"aqua",w:"light_blue",rgb:3847130,f:"east",hx:1,hz:0}}
summon villager -90.5 65 -13.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -90.5 65 -13.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -90.5 67.3 -13.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -90.5 65 -25.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -90.5 65 -25.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -90.5 67.3 -25.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t5] bw.team 5
$place template bw:$(theme)/island_white -80 52 -44 counterclockwise_90
summon marker -76.5 65 -54.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t6"]}
summon marker -76.5 65 -51.5 {Tags:["bw.ent","bw.chest"]}
summon marker -72.5 65 -54.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t6"],Rotation:[270f,0f]}
summon marker -63.5 65 -54.5 {Tags:["bw.ent","bw.home","bw.base","bw.t6"],data:{t:6,n:"White",c:"white",w:"white",rgb:16383998,f:"east",hx:1,hz:0}}
summon villager -73.5 65 -48.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -73.5 65 -48.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -73.5 67.3 -48.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -73.5 65 -60.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -73.5 65 -60.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -73.5 67.3 -60.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t6] bw.team 6
$place template bw:$(theme)/island_pink -49 52 -91 none
summon marker -37.5 65 -87.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t7"]}
summon marker -40.5 65 -87.5 {Tags:["bw.ent","bw.chest"]}
summon marker -37.5 65 -83.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t7"],Rotation:[0f,0f]}
summon marker -37.5 65 -74.5 {Tags:["bw.ent","bw.home","bw.base","bw.t7"],data:{t:7,n:"Pink",c:"light_purple",w:"pink",rgb:15961002,f:"south",hx:0,hz:1}}
summon villager -43.5 65 -84.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -43.5 65 -84.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -43.5 67.3 -84.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -31.5 65 -84.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -31.5 65 -84.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -31.5 67.3 -84.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t7] bw.team 7
$place template bw:$(theme)/island_gray -11 52 -100 none
summon marker 0.5 65 -96.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t8"]}
summon marker -2.5 65 -96.5 {Tags:["bw.ent","bw.chest"]}
summon marker 0.5 65 -92.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t8"],Rotation:[0f,0f]}
summon marker 0.5 65 -83.5 {Tags:["bw.ent","bw.home","bw.base","bw.t8"],data:{t:8,n:"Gray",c:"dark_gray",w:"gray",rgb:4673362,f:"south",hx:0,hz:1}}
summon villager -5.5 65 -93.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -5.5 65 -93.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -5.5 67.3 -93.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 6.5 65 -93.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 6.5 65 -93.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 6.5 67.3 -93.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t8] bw.team 8
$place template bw:$(theme)/island_orange 27 52 -91 none
summon marker 38.5 65 -87.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t9"]}
summon marker 35.5 65 -87.5 {Tags:["bw.ent","bw.chest"]}
summon marker 38.5 65 -83.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t9"],Rotation:[0f,0f]}
summon marker 38.5 65 -74.5 {Tags:["bw.ent","bw.home","bw.base","bw.t9"],data:{t:9,n:"Orange",c:"gold",w:"orange",rgb:16351261,f:"south",hx:0,hz:1}}
summon villager 32.5 65 -84.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 32.5 65 -84.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 32.5 67.3 -84.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 44.5 65 -84.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 44.5 65 -84.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 44.5 67.3 -84.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t9] bw.team 9
$place template bw:$(theme)/island_purple 80 52 -66 clockwise_90
summon marker 77.5 65 -54.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t10"]}
summon marker 77.5 65 -57.5 {Tags:["bw.ent","bw.chest"]}
summon marker 73.5 65 -54.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t10"],Rotation:[90f,0f]}
summon marker 64.5 65 -54.5 {Tags:["bw.ent","bw.home","bw.base","bw.t10"],data:{t:10,n:"Purple",c:"dark_purple",w:"purple",rgb:8991416,f:"west",hx:-1,hz:0}}
summon villager 74.5 65 -60.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 74.5 65 -60.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 74.5 67.3 -60.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 74.5 65 -48.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 74.5 65 -48.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 74.5 67.3 -48.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t10] bw.team 10
$place template bw:$(theme)/island_green 97 52 -31 clockwise_90
summon marker 94.5 65 -19.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t11"]}
summon marker 94.5 65 -22.5 {Tags:["bw.ent","bw.chest"]}
summon marker 90.5 65 -19.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t11"],Rotation:[90f,0f]}
summon marker 81.5 65 -19.5 {Tags:["bw.ent","bw.home","bw.base","bw.t11"],data:{t:11,n:"Forest",c:"dark_green",w:"green",rgb:6192150,f:"west",hx:-1,hz:0}}
summon villager 91.5 65 -25.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 91.5 65 -25.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 91.5 67.3 -25.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 91.5 65 -13.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 91.5 65 -13.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 91.5 67.3 -13.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t11] bw.team 11
$place template bw:$(theme)/island_cyan 97 52 9 clockwise_90
summon marker 94.5 65 20.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t12"]}
summon marker 94.5 65 17.5 {Tags:["bw.ent","bw.chest"]}
summon marker 90.5 65 20.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t12"],Rotation:[90f,0f]}
summon marker 81.5 65 20.5 {Tags:["bw.ent","bw.home","bw.base","bw.t12"],data:{t:12,n:"Cyan",c:"dark_aqua",w:"cyan",rgb:1481884,f:"west",hx:-1,hz:0}}
summon villager 91.5 65 14.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 91.5 65 14.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 91.5 67.3 14.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 91.5 65 26.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 91.5 65 26.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 91.5 67.3 26.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t12] bw.team 12
$place template bw:$(theme)/island_brown 80 52 44 clockwise_90
summon marker 77.5 65 55.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t13"]}
summon marker 77.5 65 52.5 {Tags:["bw.ent","bw.chest"]}
summon marker 73.5 65 55.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t13"],Rotation:[90f,0f]}
summon marker 64.5 65 55.5 {Tags:["bw.ent","bw.home","bw.base","bw.t13"],data:{t:13,n:"Brown",c:"dark_red",w:"brown",rgb:8606770,f:"west",hx:-1,hz:0}}
summon villager 74.5 65 49.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 74.5 65 49.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 74.5 67.3 49.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 74.5 65 61.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 74.5 65 61.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 74.5 67.3 61.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t13] bw.team 13
$place template bw:$(theme)/island_light_gray 49 52 91 180
summon marker 38.5 65 88.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t14"]}
summon marker 41.5 65 88.5 {Tags:["bw.ent","bw.chest"]}
summon marker 38.5 65 84.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t14"],Rotation:[180f,0f]}
summon marker 38.5 65 75.5 {Tags:["bw.ent","bw.home","bw.base","bw.t14"],data:{t:14,n:"Silver",c:"gray",w:"light_gray",rgb:10329495,f:"north",hx:0,hz:-1}}
summon villager 44.5 65 85.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 44.5 65 85.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 44.5 67.3 85.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 32.5 65 85.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 32.5 65 85.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 32.5 67.3 85.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t14] bw.team 14
$place template bw:$(theme)/diamond -5 56 43 none
$place template bw:$(theme)/diamond -26 56 39 none
$place template bw:$(theme)/diamond -43 56 25 none
$place template bw:$(theme)/diamond -52 56 6 none
$place template bw:$(theme)/diamond -52 56 -16 none
$place template bw:$(theme)/diamond -43 56 -35 none
$place template bw:$(theme)/diamond -26 56 -49 none
$place template bw:$(theme)/diamond -5 56 -53 none
$place template bw:$(theme)/diamond 16 56 -49 none
$place template bw:$(theme)/diamond 33 56 -35 none
$place template bw:$(theme)/diamond 42 56 -16 none
$place template bw:$(theme)/diamond 42 56 6 none
$place template bw:$(theme)/diamond 33 56 25 none
$place template bw:$(theme)/diamond 16 56 39 none
summon marker 0.5 65 48.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 0.5 68 48.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 0.5 68.9 48.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -20.5 65 44.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -20.5 68 44.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -20.5 68.9 44.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -37.5 65 30.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -37.5 68 30.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -37.5 68.9 30.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -46.5 65 11.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -46.5 68 11.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -46.5 68.9 11.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -46.5 65 -10.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -46.5 68 -10.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -46.5 68.9 -10.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -37.5 65 -29.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -37.5 68 -29.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -37.5 68.9 -29.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -20.5 65 -43.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -20.5 68 -43.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -20.5 68.9 -43.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 0.5 65 -47.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 0.5 68 -47.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 0.5 68.9 -47.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 21.5 65 -43.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 21.5 68 -43.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 21.5 68.9 -43.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 38.5 65 -29.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 38.5 68 -29.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 38.5 68.9 -29.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 47.5 65 -10.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 47.5 68 -10.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 47.5 68.9 -10.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 47.5 65 11.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 47.5 68 11.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 47.5 68.9 11.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 38.5 65 30.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 38.5 68 30.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 38.5 68.9 30.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 21.5 65 44.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 21.5 68 44.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 21.5 68.9 44.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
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
