function wl:car/stats
scoreboard players operation #k wl.v = #tank wl.v
scoreboard players operation #k wl.v /= #100 wl.v
scoreboard players operation #min wl.v = @s wl.fuel
scoreboard players operation #min wl.v /= #k wl.v
