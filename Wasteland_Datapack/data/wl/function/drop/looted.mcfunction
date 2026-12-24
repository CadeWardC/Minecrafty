advancement revoke @s only wl:airdrop
execute if score #drop wl.v matches 3 run function wl:drop/done
scoreboard players set #xp wl.v 100
function wl:skill/gain_scavenging
tellraw @a[predicate=wl:overworld] [{selector:"@s",color:"gold"},{"text": " got the air drop.", "color": "gold"}]
