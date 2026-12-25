scoreboard players operation #bk_t wl.v = #now wl.v
scoreboard players set #bk wl.v 1
execute store result score #bk_code wl.v run random value 1000..9999
execute store result score #bk_x wl.v run data get entity @s Pos[0]
execute store result score #bk_z wl.v run data get entity @s Pos[2]
# far enough in one direction, anything in the other
execute store result score #a wl.v run random value 180..420
execute store result score #b wl.v run random value -420..420
execute store result score #r wl.v run random value 0..3
scoreboard players set #-1 wl.v -1
execute if score #r wl.v matches 1 run scoreboard players operation #a wl.v *= #-1 wl.v
execute if score #r wl.v matches 3 run scoreboard players operation #a wl.v *= #-1 wl.v
execute if score #r wl.v matches 0..1 run scoreboard players operation #bk_x wl.v += #a wl.v
execute if score #r wl.v matches 0..1 run scoreboard players operation #bk_z wl.v += #b wl.v
execute if score #r wl.v matches 2..3 run scoreboard players operation #bk_x wl.v += #b wl.v
execute if score #r wl.v matches 2..3 run scoreboard players operation #bk_z wl.v += #a wl.v
function wl:bunker/keep
