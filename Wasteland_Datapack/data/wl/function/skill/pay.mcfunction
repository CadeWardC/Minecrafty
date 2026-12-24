execute if score #hits wl.v matches ..0 run return 0
scoreboard players remove #hits wl.v 1
scoreboard players set #can wl.v 0
execute if score #paid_gunplay wl.v matches 0 if score @s wl.gunplay matches 1.. run scoreboard players add #can wl.v 1
execute if score #paid_melee wl.v matches 0 if score @s wl.melee matches 1.. run scoreboard players add #can wl.v 1
execute if score #paid_stealth wl.v matches 0 if score @s wl.stealth matches 1.. run scoreboard players add #can wl.v 1
execute if score #paid_medic wl.v matches 0 if score @s wl.medic matches 1.. run scoreboard players add #can wl.v 1
execute if score #paid_scavenging wl.v matches 0 if score @s wl.scavenging matches 1.. run scoreboard players add #can wl.v 1
execute if score #paid_digging wl.v matches 0 if score @s wl.digging matches 1.. run scoreboard players add #can wl.v 1
execute if score #paid_building wl.v matches 0 if score @s wl.building matches 1.. run scoreboard players add #can wl.v 1
execute if score #paid_driving wl.v matches 0 if score @s wl.driving matches 1.. run scoreboard players add #can wl.v 1
execute if score #paid_mechanics wl.v matches 0 if score @s wl.mechanics matches 1.. run scoreboard players add #can wl.v 1
execute if score #can wl.v matches 0 run return 0
execute store result score #pick wl.v run random value 0..999999
scoreboard players operation #pick wl.v %= #can wl.v
scoreboard players add #pick wl.v 1
execute if score #paid_gunplay wl.v matches 0 if score @s wl.gunplay matches 1.. run scoreboard players remove #pick wl.v 1
execute if score #paid_gunplay wl.v matches 0 if score @s wl.gunplay matches 1.. if score #pick wl.v matches 0 run return run function wl:skill/hit_gunplay
execute if score #paid_melee wl.v matches 0 if score @s wl.melee matches 1.. run scoreboard players remove #pick wl.v 1
execute if score #paid_melee wl.v matches 0 if score @s wl.melee matches 1.. if score #pick wl.v matches 0 run return run function wl:skill/hit_melee
execute if score #paid_stealth wl.v matches 0 if score @s wl.stealth matches 1.. run scoreboard players remove #pick wl.v 1
execute if score #paid_stealth wl.v matches 0 if score @s wl.stealth matches 1.. if score #pick wl.v matches 0 run return run function wl:skill/hit_stealth
execute if score #paid_medic wl.v matches 0 if score @s wl.medic matches 1.. run scoreboard players remove #pick wl.v 1
execute if score #paid_medic wl.v matches 0 if score @s wl.medic matches 1.. if score #pick wl.v matches 0 run return run function wl:skill/hit_medic
execute if score #paid_scavenging wl.v matches 0 if score @s wl.scavenging matches 1.. run scoreboard players remove #pick wl.v 1
execute if score #paid_scavenging wl.v matches 0 if score @s wl.scavenging matches 1.. if score #pick wl.v matches 0 run return run function wl:skill/hit_scavenging
execute if score #paid_digging wl.v matches 0 if score @s wl.digging matches 1.. run scoreboard players remove #pick wl.v 1
execute if score #paid_digging wl.v matches 0 if score @s wl.digging matches 1.. if score #pick wl.v matches 0 run return run function wl:skill/hit_digging
execute if score #paid_building wl.v matches 0 if score @s wl.building matches 1.. run scoreboard players remove #pick wl.v 1
execute if score #paid_building wl.v matches 0 if score @s wl.building matches 1.. if score #pick wl.v matches 0 run return run function wl:skill/hit_building
execute if score #paid_driving wl.v matches 0 if score @s wl.driving matches 1.. run scoreboard players remove #pick wl.v 1
execute if score #paid_driving wl.v matches 0 if score @s wl.driving matches 1.. if score #pick wl.v matches 0 run return run function wl:skill/hit_driving
execute if score #paid_mechanics wl.v matches 0 if score @s wl.mechanics matches 1.. run scoreboard players remove #pick wl.v 1
execute if score #paid_mechanics wl.v matches 0 if score @s wl.mechanics matches 1.. if score #pick wl.v matches 0 run return run function wl:skill/hit_mechanics
