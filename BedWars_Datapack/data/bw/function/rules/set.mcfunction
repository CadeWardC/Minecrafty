execute if data storage bw:cfg rules run function bw:rules/restore
execute in minecraft:overworld store result storage bw:cfg rules.keep_inventory int 1 run gamerule keep_inventory
execute in minecraft:overworld store result storage bw:cfg rules.immediate_respawn int 1 run gamerule immediate_respawn
execute in minecraft:overworld store result storage bw:cfg rules.show_death_messages int 1 run gamerule show_death_messages
execute in minecraft:overworld store result storage bw:cfg rules.mob_griefing int 1 run gamerule mob_griefing
execute in minecraft:overworld store result storage bw:cfg rules.natural_health_regeneration int 1 run gamerule natural_health_regeneration
execute in minecraft:overworld store result storage bw:cfg rules.advance_time int 1 run gamerule advance_time
execute in minecraft:overworld store result storage bw:cfg rules.block_drops int 1 run gamerule block_drops
execute in minecraft:overworld store result storage bw:cfg rules.fall_damage int 1 run gamerule fall_damage
execute in minecraft:overworld store result storage bw:cfg rules.spawn_phantoms int 1 run gamerule spawn_phantoms
execute in minecraft:overworld store result storage bw:cfg rules.spawn_wandering_traders int 1 run gamerule spawn_wandering_traders
execute in minecraft:overworld store result storage bw:cfg rules.locator_bar int 1 run gamerule locator_bar
execute in minecraft:overworld store result storage bw:cfg rules.pvp int 1 run gamerule pvp
execute in minecraft:overworld store result storage bw:cfg rules.tnt_explodes int 1 run gamerule tnt_explodes
execute in minecraft:overworld run gamerule keep_inventory true
execute in minecraft:overworld run gamerule immediate_respawn true
execute in minecraft:overworld run gamerule show_death_messages false
execute in minecraft:overworld run gamerule mob_griefing false
execute in minecraft:overworld run gamerule natural_health_regeneration false
execute in minecraft:overworld run gamerule advance_time false
execute in minecraft:overworld run gamerule block_drops true
execute in minecraft:overworld run gamerule fall_damage true
execute in minecraft:overworld run gamerule spawn_phantoms false
execute in minecraft:overworld run gamerule spawn_wandering_traders false
execute in minecraft:overworld run gamerule locator_bar false
execute in minecraft:overworld run gamerule pvp true
execute in minecraft:overworld run gamerule tnt_explodes true
execute in bw:arena run gamerule keep_inventory true
execute in bw:arena run gamerule immediate_respawn true
execute in bw:arena run gamerule show_death_messages false
execute in bw:arena run gamerule mob_griefing false
execute in bw:arena run gamerule natural_health_regeneration false
execute in bw:arena run gamerule advance_time false
execute in bw:arena run gamerule block_drops true
execute in bw:arena run gamerule fall_damage true
execute in bw:arena run gamerule spawn_phantoms false
execute in bw:arena run gamerule spawn_wandering_traders false
execute in bw:arena run gamerule locator_bar false
execute in bw:arena run gamerule pvp true
execute in bw:arena run gamerule tnt_explodes true
