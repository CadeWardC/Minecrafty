execute if block ~ ~.5 ~ minecraft:jukebox run function wl:bench/older
execute unless entity @s[tag=wl.b] if block ~ ~.5 ~ minecraft:barrel[open=true] run return run function wl:bench/retire
execute if entity @s[tag=wl.b_workbench] run return run execute unless block ~ ~.5 ~ minecraft:crafting_table run function wl:bench/broken
execute unless block ~ ~.5 ~ minecraft:barrel run return run function wl:bench/broken
execute if block ~ ~.5 ~ minecraft:barrel[open=false] unless entity @s[tag=wl.open] run return 0
execute if block ~ ~.5 ~ minecraft:barrel[open=false] positioned ~ ~.5 ~ run return run function wl:ui/close
execute if entity @s[tag=!wl.b] positioned ~ ~.5 ~ run return run function wl:ui/gun_bench/tick
execute if entity @s[tag=wl.b_garage_bench] positioned ~ ~.5 ~ run return run function wl:ui/garage_bench/tick
execute if entity @s[tag=wl.b_air_bench] positioned ~ ~.5 ~ run return run function wl:ui/air_bench/tick
execute if entity @s[tag=wl.b_elec_bench] positioned ~ ~.5 ~ run return run function wl:ui/elec_bench/tick
execute if entity @s[tag=wl.b_attach_bench] positioned ~ ~.5 ~ run return run function wl:ui/attach_bench/tick
