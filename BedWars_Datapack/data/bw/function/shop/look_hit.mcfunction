tag @e[type=chest_minecart,tag=bw.cur] remove bw.cur
scoreboard players operation #own bw.v = @s bw.id
execute as @e[type=chest_minecart,tag=bw.cart] if score @s bw.id = #own bw.v run tag @s add bw.cur
execute unless entity @e[type=chest_minecart,tag=bw.cur,limit=1] at @e[type=interaction,tag=bw.npc,tag=bw.ent,sort=nearest,limit=1] run function bw:shop/cart_new
# Take the nearest villager first, then check which one it is (a tag inside the selector would match either villager)
execute as @e[type=interaction,tag=bw.npc,tag=bw.ent,sort=nearest,limit=1] if entity @s[tag=bw.nupg] unless score @e[type=chest_minecart,tag=bw.cur,limit=1] bw.page matches 9 as @e[type=chest_minecart,tag=bw.cur,limit=1] run function bw:shop/cart_kind {p:9}
execute as @e[type=interaction,tag=bw.npc,tag=bw.ent,sort=nearest,limit=1] if entity @s[tag=bw.nshop] unless score @e[type=chest_minecart,tag=bw.cur,limit=1] bw.page matches 1..6 as @e[type=chest_minecart,tag=bw.cur,limit=1] run function bw:shop/cart_kind {p:1}
scoreboard players set @e[type=chest_minecart,tag=bw.cur,limit=1] bw.life 6
# The cart is 0.7 high: put it where the player is looking (feet, waist, chest, head)
execute positioned ~ ~1.45 ~ if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,dx=0] at @e[type=interaction,tag=bw.npc,tag=bw.ent,sort=nearest,limit=1] run return run tp @e[type=chest_minecart,tag=bw.cur,limit=1] ~ ~ ~
execute positioned ~ ~1.02 ~ if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,dx=0] at @e[type=interaction,tag=bw.npc,tag=bw.ent,sort=nearest,limit=1] run return run tp @e[type=chest_minecart,tag=bw.cur,limit=1] ~ ~0.42 ~
execute positioned ~ ~0.58 ~ if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,dx=0] at @e[type=interaction,tag=bw.npc,tag=bw.ent,sort=nearest,limit=1] run return run tp @e[type=chest_minecart,tag=bw.cur,limit=1] ~ ~0.85 ~
execute at @e[type=interaction,tag=bw.npc,tag=bw.ent,sort=nearest,limit=1] run tp @e[type=chest_minecart,tag=bw.cur,limit=1] ~ ~1.3 ~
