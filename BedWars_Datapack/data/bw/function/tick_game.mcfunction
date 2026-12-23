execute as @a[tag=bw.in,scores={bw.state=1}] at @s if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,distance=..14] run function bw:shop/player
execute as @a[tag=bw.in,scores={bw.state=1}] at @s if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,distance=..6] run function bw:shop/look
execute as @e[type=chest_minecart,tag=bw.cart] at @s run function bw:shop/cart_tick
execute as @a[tag=bw.in,scores={bw.state=1}] at @s unless items entity @s weapon.mainhand * run function bw:fist/check
execute as @a[tag=bw.in,scores={bw.state=1},gamemode=survival] if items entity @s weapon.mainhand * run gamemode adventure @s
# Keep the food bar full: a one-tick top-up when food drops. It heals nobody because natural healing is off (rules/set)
effect give @a[tag=bw.in,scores={bw.state=1,bw.food=..19}] saturation 1 0 true
effect clear @a[tag=bw.in,scores={bw.state=1,bw.food=20..}] saturation
kill @e[type=armor_stand,tag=bw.boomer]
execute as @a[tag=bw.in,scores={bw.lht=1..}] run scoreboard players remove @s bw.lht 1
execute as @e[type=player,tag=bw.in,scores={bw.deaths=1..,bw.state=1}] run function bw:player/died
execute as @e[type=player,tag=bw.in,scores={bw.state=1}] at @s unless entity @s[x=-127,y=31,z=-127,dx=254,dy=120,dz=254] run kill @s
execute as @a[tag=bw.in,scores={bw.state=2..3}] at @s unless entity @s[x=-127,y=31,z=-127,dx=254,dy=120,dz=254] in bw:arena run tp @s 0 95 0
execute as @e[type=marker,tag=bw.base,scores={bw.bed=1}] at @s unless block ~ ~ ~ #minecraft:beds run function bw:bed/missing
execute if score #state bw.v matches 3 as @e[type=marker,tag=bw.gen,scores={bw.rate=1..}] at @s run function bw:gen/tick
execute as @e[type=item_display,tag=bw.spin] at @s run tp @s ~ ~ ~ ~8 ~
execute in bw:arena as @e[type=item,distance=0..,tag=!bw.seen] run function bw:item/new
execute as @a[tag=bw.in,scores={bw.utnt=1..,bw.state=1}] at @s run function bw:use/tnt
execute as @a[tag=bw.in,scores={bw.ufb=1..,bw.state=1}] at @s run function bw:use/fireball
execute as @a[tag=bw.in,scores={bw.ugo=1..,bw.state=1}] at @s run function bw:use/golem
execute as @a[tag=bw.in,scores={bw.uto=1..,bw.state=1}] at @s run function bw:use/tower
execute as @a[tag=bw.in,scores={bw.umi=1..,bw.state=1}] at @s run function bw:use/milk
execute as @e[type=marker,tag=bw.fbm] at @s run function bw:fx/fb_tick
execute as @e[type=tnt,tag=bw.tnt] at @s run function bw:fx/tnt_tick
execute in bw:arena as @e[type=egg,distance=0..] at @s run function bw:fx/egg_tick
execute in bw:arena as @e[type=snowball,distance=0..,tag=!bw.bb] at @s run function bw:fx/bug_new
execute as @e[type=marker,tag=bw.bbm] at @s run function bw:fx/bug_tick
execute in bw:arena run kill @e[type=chicken,distance=0..]
