scoreboard players set #wall wl.v 0
$execute rotated $(yaw) $(pit) positioned ^-0.6 ^1.3 ^$(far) unless block ~ ~ ~ #wl:walk_through run scoreboard players set #wall wl.v 1
$execute rotated $(yaw) $(pit) positioned ^0 ^1.3 ^$(far) unless block ~ ~ ~ #wl:walk_through run scoreboard players set #wall wl.v 1
$execute rotated $(yaw) $(pit) positioned ^0.6 ^1.3 ^$(far) unless block ~ ~ ~ #wl:walk_through run scoreboard players set #wall wl.v 1
execute if score #wall wl.v matches 1 run function wl:car/crash
