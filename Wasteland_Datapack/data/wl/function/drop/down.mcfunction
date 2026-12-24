kill @s
scoreboard players set #drop wl.v 3
execute at @e[type=minecraft:marker,tag=wl.drop,limit=1] run setblock ~ ~ ~ minecraft:barrel[facing=up]{LootTable:"wl:cache/airdrop",CustomName:"Air Drop"}
playsound minecraft:block.anvil.land block @a ~ ~ ~ 1.5 .7
