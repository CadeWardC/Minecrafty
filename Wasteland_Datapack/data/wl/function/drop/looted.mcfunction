advancement revoke @s only wl:airdrop
execute if score #drop wl.v matches 3 run function wl:drop/done
execute if score #dkind wl.v matches 0 run scoreboard players set #xp wl.v 100
execute if score #dkind wl.v matches 1 run scoreboard players set #xp wl.v 140
execute if score #dkind wl.v matches 2 run scoreboard players set #xp wl.v 180
execute if score #dkind wl.v matches 3 run scoreboard players set #xp wl.v 250
function wl:skill/gain_scavenging
execute if score #dkind wl.v matches 0 run tellraw @a[predicate=wl:overworld] [{selector:"@s",color:"gold"},{"text": " got the air drop.", "color": "gold"}]
execute if score #dkind wl.v matches 1 run tellraw @a[predicate=wl:overworld] [{selector:"@s",color:"gold"},{"text": " cleaned out the crashed helicopter.", "color": "gold"}]
execute if score #dkind wl.v matches 2 run tellraw @a[predicate=wl:overworld] [{selector:"@s",color:"gold"},{"text": " cleaned out the crashed cargo plane.", "color": "gold"}]
execute if score #dkind wl.v matches 3 run tellraw @a[predicate=wl:overworld] [{selector:"@s",color:"gold"},{"text": " cleaned out the downed gunship.", "color": "gold"}]
