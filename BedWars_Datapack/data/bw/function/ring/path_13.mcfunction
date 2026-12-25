$place template bw:$(theme)/middle_big -19 48 -20 none
$place template bw:$(theme)/island_red 11 52 94 180
summon marker 0.5 65 91.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t1"]}
summon marker 3.5 65 91.5 {Tags:["bw.ent","bw.chest"]}
summon marker 0.5 65 87.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t1"],Rotation:[180f,0f]}
summon marker 0.5 65 78.5 {Tags:["bw.ent","bw.home","bw.base","bw.t1"],data:{t:1,n:"Red",c:"red",w:"red",rgb:11546150,f:"north",hx:0,hz:-1}}
summon villager 6.5 65 88.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 6.5 65 88.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 6.5 67.3 88.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -5.5 65 88.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -5.5 65 88.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -5.5 67.3 88.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t1] bw.team 1
$place template bw:$(theme)/island_blue -27 52 84 180
summon marker -37.5 65 81.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t2"]}
summon marker -34.5 65 81.5 {Tags:["bw.ent","bw.chest"]}
summon marker -37.5 65 77.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t2"],Rotation:[180f,0f]}
summon marker -37.5 65 68.5 {Tags:["bw.ent","bw.home","bw.base","bw.t2"],data:{t:2,n:"Blue",c:"blue",w:"blue",rgb:3949738,f:"north",hx:0,hz:-1}}
summon villager -31.5 65 78.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -31.5 65 78.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -31.5 67.3 78.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -43.5 65 78.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -43.5 65 78.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -43.5 67.3 78.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t2] bw.team 2
$place template bw:$(theme)/island_lime -79 52 58 counterclockwise_90
summon marker -75.5 65 47.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t3"]}
summon marker -75.5 65 50.5 {Tags:["bw.ent","bw.chest"]}
summon marker -71.5 65 47.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t3"],Rotation:[270f,0f]}
summon marker -62.5 65 47.5 {Tags:["bw.ent","bw.home","bw.base","bw.t3"],data:{t:3,n:"Green",c:"green",w:"lime",rgb:8439583,f:"east",hx:1,hz:0}}
summon villager -72.5 65 53.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -72.5 65 53.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -72.5 67.3 53.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -72.5 65 41.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -72.5 65 41.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -72.5 67.3 41.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t3] bw.team 3
$place template bw:$(theme)/island_yellow -93 52 21 counterclockwise_90
summon marker -89.5 65 10.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t4"]}
summon marker -89.5 65 13.5 {Tags:["bw.ent","bw.chest"]}
summon marker -85.5 65 10.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t4"],Rotation:[270f,0f]}
summon marker -76.5 65 10.5 {Tags:["bw.ent","bw.home","bw.base","bw.t4"],data:{t:4,n:"Yellow",c:"yellow",w:"yellow",rgb:16701501,f:"east",hx:1,hz:0}}
summon villager -86.5 65 16.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -86.5 65 16.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -86.5 67.3 16.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -86.5 65 4.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -86.5 65 4.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -86.5 67.3 4.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t4] bw.team 4
$place template bw:$(theme)/island_light_blue -88 52 -18 counterclockwise_90
summon marker -84.5 65 -28.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t5"]}
summon marker -84.5 65 -25.5 {Tags:["bw.ent","bw.chest"]}
summon marker -80.5 65 -28.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t5"],Rotation:[270f,0f]}
summon marker -71.5 65 -28.5 {Tags:["bw.ent","bw.home","bw.base","bw.t5"],data:{t:5,n:"Aqua",c:"aqua",w:"light_blue",rgb:3847130,f:"east",hx:1,hz:0}}
summon villager -81.5 65 -22.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -81.5 65 -22.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -81.5 67.3 -22.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -81.5 65 -34.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -81.5 65 -34.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -81.5 67.3 -34.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t5] bw.team 5
$place template bw:$(theme)/island_white -66 52 -73 none
summon marker -54.5 65 -69.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t6"]}
summon marker -57.5 65 -69.5 {Tags:["bw.ent","bw.chest"]}
summon marker -54.5 65 -65.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t6"],Rotation:[0f,0f]}
summon marker -54.5 65 -56.5 {Tags:["bw.ent","bw.home","bw.base","bw.t6"],data:{t:6,n:"White",c:"white",w:"white",rgb:16383998,f:"south",hx:0,hz:1}}
summon villager -60.5 65 -66.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -60.5 65 -66.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -60.5 67.3 -66.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -48.5 65 -66.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -48.5 65 -66.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -48.5 67.3 -66.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t6] bw.team 6
$place template bw:$(theme)/island_pink -31 52 -91 none
summon marker -19.5 65 -87.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t7"]}
summon marker -22.5 65 -87.5 {Tags:["bw.ent","bw.chest"]}
summon marker -19.5 65 -83.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t7"],Rotation:[0f,0f]}
summon marker -19.5 65 -74.5 {Tags:["bw.ent","bw.home","bw.base","bw.t7"],data:{t:7,n:"Pink",c:"light_purple",w:"pink",rgb:15961002,f:"south",hx:0,hz:1}}
summon villager -25.5 65 -84.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -25.5 65 -84.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display -25.5 67.3 -84.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager -13.5 65 -84.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction -13.5 65 -84.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display -13.5 67.3 -84.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t7] bw.team 7
$place template bw:$(theme)/island_gray 9 52 -91 none
summon marker 20.5 65 -87.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t8"]}
summon marker 17.5 65 -87.5 {Tags:["bw.ent","bw.chest"]}
summon marker 20.5 65 -83.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t8"],Rotation:[0f,0f]}
summon marker 20.5 65 -74.5 {Tags:["bw.ent","bw.home","bw.base","bw.t8"],data:{t:8,n:"Gray",c:"dark_gray",w:"gray",rgb:4673362,f:"south",hx:0,hz:1}}
summon villager 14.5 65 -84.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 14.5 65 -84.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 14.5 67.3 -84.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 26.5 65 -84.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 26.5 65 -84.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 26.5 67.3 -84.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t8] bw.team 8
$place template bw:$(theme)/island_orange 44 52 -73 none
summon marker 55.5 65 -69.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t9"]}
summon marker 52.5 65 -69.5 {Tags:["bw.ent","bw.chest"]}
summon marker 55.5 65 -65.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t9"],Rotation:[0f,0f]}
summon marker 55.5 65 -56.5 {Tags:["bw.ent","bw.home","bw.base","bw.t9"],data:{t:9,n:"Orange",c:"gold",w:"orange",rgb:16351261,f:"south",hx:0,hz:1}}
summon villager 49.5 65 -66.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 49.5 65 -66.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 49.5 67.3 -66.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 61.5 65 -66.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 61.5 65 -66.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 61.5 67.3 -66.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t9] bw.team 9
$place template bw:$(theme)/island_purple 88 52 -40 clockwise_90
summon marker 85.5 65 -28.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t10"]}
summon marker 85.5 65 -31.5 {Tags:["bw.ent","bw.chest"]}
summon marker 81.5 65 -28.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t10"],Rotation:[90f,0f]}
summon marker 72.5 65 -28.5 {Tags:["bw.ent","bw.home","bw.base","bw.t10"],data:{t:10,n:"Purple",c:"dark_purple",w:"purple",rgb:8991416,f:"west",hx:-1,hz:0}}
summon villager 82.5 65 -34.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 82.5 65 -34.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 82.5 67.3 -34.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 82.5 65 -22.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 82.5 65 -22.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 82.5 67.3 -22.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t10] bw.team 10
$place template bw:$(theme)/island_green 93 52 -1 clockwise_90
summon marker 90.5 65 10.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t11"]}
summon marker 90.5 65 7.5 {Tags:["bw.ent","bw.chest"]}
summon marker 86.5 65 10.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t11"],Rotation:[90f,0f]}
summon marker 77.5 65 10.5 {Tags:["bw.ent","bw.home","bw.base","bw.t11"],data:{t:11,n:"Forest",c:"dark_green",w:"green",rgb:6192150,f:"west",hx:-1,hz:0}}
summon villager 87.5 65 4.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 87.5 65 4.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 87.5 67.3 4.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 87.5 65 16.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 87.5 65 16.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 87.5 67.3 16.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t11] bw.team 11
$place template bw:$(theme)/island_cyan 79 52 36 clockwise_90
summon marker 76.5 65 47.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t12"]}
summon marker 76.5 65 44.5 {Tags:["bw.ent","bw.chest"]}
summon marker 72.5 65 47.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t12"],Rotation:[90f,0f]}
summon marker 63.5 65 47.5 {Tags:["bw.ent","bw.home","bw.base","bw.t12"],data:{t:12,n:"Cyan",c:"dark_aqua",w:"cyan",rgb:1481884,f:"west",hx:-1,hz:0}}
summon villager 73.5 65 41.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 73.5 65 41.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 73.5 67.3 41.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 73.5 65 53.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[180f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 73.5 65 53.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 73.5 67.3 53.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t12] bw.team 12
$place template bw:$(theme)/island_brown 49 52 84 180
summon marker 38.5 65 81.5 {Tags:["bw.ent","bw.home","bw.gen","bw.t13"]}
summon marker 41.5 65 81.5 {Tags:["bw.ent","bw.chest"]}
summon marker 38.5 65 77.5 {Tags:["bw.ent","bw.home","bw.spawn","bw.t13"],Rotation:[180f,0f]}
summon marker 38.5 65 68.5 {Tags:["bw.ent","bw.home","bw.base","bw.t13"],data:{t:13,n:"Brown",c:"dark_red",w:"brown",rgb:8606770,f:"north",hx:0,hz:-1}}
summon villager 44.5 65 78.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[90f,0f],Tags:["bw.ent","bw.nshop"],VillagerData:{profession:"minecraft:armorer",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 44.5 65 78.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nshop"]}
summon text_display 44.5 67.3 78.5 {billboard:"center",Tags:["bw.ent","bw.nshop"],text:["",{text:"ITEM SHOP",color:"yellow",bold:true},{text:"\nRight-click",color:"gray"}]}
summon villager 32.5 65 78.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[270f,0f],Tags:["bw.ent","bw.nupg"],VillagerData:{profession:"minecraft:cleric",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 32.5 65 78.5 {width:0.7f,height:2.0f,response:1b,Tags:["bw.npc","bw.ent","bw.nupg"]}
summon text_display 32.5 67.3 78.5 {billboard:"center",Tags:["bw.ent","bw.nupg"],text:["",{text:"TEAM UPGRADES",color:"aqua",bold:true},{text:"\nRight-click",color:"gray"}]}
scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t13] bw.team 13
$place template bw:$(theme)/diamond -5 56 40 none
$place template bw:$(theme)/diamond -26 56 35 none
$place template bw:$(theme)/diamond -42 56 21 none
$place template bw:$(theme)/diamond -50 56 0 none
$place template bw:$(theme)/diamond -47 56 -21 none
$place template bw:$(theme)/diamond -35 56 -39 none
$place template bw:$(theme)/diamond -16 56 -49 none
$place template bw:$(theme)/diamond 6 56 -49 none
$place template bw:$(theme)/diamond 25 56 -39 none
$place template bw:$(theme)/diamond 37 56 -21 none
$place template bw:$(theme)/diamond 40 56 0 none
$place template bw:$(theme)/diamond 32 56 21 none
$place template bw:$(theme)/diamond 16 56 35 none
summon marker 0.5 65 45.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 0.5 68 45.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 0.5 68.9 45.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -20.5 65 40.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -20.5 68 40.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -20.5 68.9 40.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -36.5 65 26.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -36.5 68 26.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -36.5 68.9 26.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -44.5 65 5.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -44.5 68 5.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -44.5 68.9 5.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -41.5 65 -15.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -41.5 68 -15.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -41.5 68.9 -15.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -29.5 65 -33.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -29.5 68 -33.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -29.5 68.9 -33.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker -10.5 65 -43.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display -10.5 68 -43.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display -10.5 68.9 -43.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 11.5 65 -43.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 11.5 68 -43.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 11.5 68.9 -43.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 30.5 65 -33.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 30.5 68 -33.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 30.5 68.9 -33.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 42.5 65 -15.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 42.5 68 -15.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 42.5 68.9 -15.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 45.5 65 5.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 45.5 68 5.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 45.5 68.9 5.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 37.5 65 26.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 37.5 68 26.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 37.5 68.9 26.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
summon marker 21.5 65 40.5 {Tags:["bw.ent","bw.dgen","bw.rgen"]}
summon item_display 21.5 68 40.5 {Tags:["bw.ent","bw.spin"],item:{id:"minecraft:diamond_block",count:1},teleport_duration:2}
summon text_display 21.5 68.9 40.5 {Tags:["bw.ent","bw.dtxt"],billboard:"center",text:{text:"Diamond",color:"aqua"}}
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
