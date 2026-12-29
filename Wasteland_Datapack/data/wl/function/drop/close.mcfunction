function wl:drop/find
execute if score #ax wl.v matches ..40 if score #az wl.v matches ..40 run scoreboard players set #near wl.v 1
# smoke is seen from farther away
execute if score #dkind wl.v matches 1.. if score #ax wl.v matches ..56 if score #az wl.v matches ..56 run scoreboard players set #near wl.v 1
