summon chest_minecart ~ ~ ~ {Tags:["bw.ent","bw.cart","bw.cur"],NoGravity:1b,Invulnerable:1b,Silent:1b,DisplayState:{id:"minecraft:barrier",Name:"minecraft:barrier"}}
team join bwcart @e[type=chest_minecart,tag=bw.cur]
scoreboard players operation @e[type=chest_minecart,tag=bw.cur] bw.id = #own bw.v
scoreboard players set @e[type=chest_minecart,tag=bw.cur] bw.page 0
