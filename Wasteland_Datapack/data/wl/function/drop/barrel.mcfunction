scoreboard players set #drop wl.v 3
execute if score #dkind wl.v matches 0 run execute at @e[type=minecraft:marker,tag=wl.drop,limit=1] run setblock ~ ~ ~ minecraft:barrel[facing=up]{LootTable:"wl:cache/airdrop",CustomName:"Air Drop"}
execute if score #dkind wl.v matches 1 run execute at @e[type=minecraft:marker,tag=wl.drop,limit=1] run setblock ~ ~ ~ minecraft:barrel[facing=up]{LootTable:"wl:cache/crash_heli",CustomName:"Crashed Helicopter"}
execute if score #dkind wl.v matches 2 run execute at @e[type=minecraft:marker,tag=wl.drop,limit=1] run setblock ~ ~ ~ minecraft:barrel[facing=up]{LootTable:"wl:cache/crash_cargo",CustomName:"Crashed Cargo Plane"}
execute if score #dkind wl.v matches 3 run execute at @e[type=minecraft:marker,tag=wl.drop,limit=1] run setblock ~ ~ ~ minecraft:barrel[facing=up]{LootTable:"wl:cache/crash_gunship",CustomName:"Downed Gunship"}
