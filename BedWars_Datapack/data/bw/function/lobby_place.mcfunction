kill @e[tag=bw.lobby]
place template bw:lobby -16 86 -515 none
summon villager 0.5 101 -506.5 {NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[0f,0f],Tags:["bw.lobby","bw.nmenu"],VillagerData:{profession:"minecraft:librarian",level:5,type:"minecraft:plains"},Offers:{Recipes:[]}}
summon interaction 0.5 101 -506.5 {width:1.3f,height:2.2f,response:1b,Tags:["bw.npc","bw.lobby","bw.nmenu"]}
summon text_display 0.5 103.3 -506.5 {billboard:"center",Tags:["bw.lobby","bw.nmenu"],text:["",{text:"BED WARS",color:"red",bold:true},{text:"\nRight-click to play",color:"gray"}]}
scoreboard players set #lobby bw.v 1
