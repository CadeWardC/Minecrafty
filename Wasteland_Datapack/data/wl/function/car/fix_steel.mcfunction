execute if score @s wl.hp >= #full wl.v run return run title @a[tag=wl.who] actionbar {"text": "Nothing to repair", "color": "yellow"}
execute if score @s wl.hp matches ..0 run scoreboard players set @s wl.hp 0
scoreboard players operation #was wl.v = @s wl.hp
scoreboard players set #n wl.v 40
scoreboard players set #lv wl.v 0
execute as @a[tag=wl.who,limit=1] run scoreboard players operation #lv wl.v = @s wl.mechanics
scoreboard players set #m wl.v 10
scoreboard players operation #m wl.v *= #lv wl.v
scoreboard players add #m wl.v 1000
scoreboard players operation #n wl.v *= #m wl.v
scoreboard players operation #n wl.v /= #1000 wl.v
scoreboard players operation @s wl.hp += #n wl.v
execute if score @s wl.hp > #full wl.v run scoreboard players operation @s wl.hp = #full wl.v
clear @a[tag=wl.who,gamemode=!creative] minecraft:music_disc_otherside[minecraft:custom_data~{wl:"steel"}] 1
scoreboard players operation #xp wl.v = @s wl.hp
scoreboard players operation #xp wl.v -= #was wl.v
scoreboard players operation #xp wl.v /= #5 wl.v
execute as @a[tag=wl.who,limit=1] run function wl:skill/gain_mechanics
playsound minecraft:block.anvil.use block @a ~ ~ ~ .6 1.3
function wl:car/tell
