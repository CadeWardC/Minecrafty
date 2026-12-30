# a big base takes more commands in a tick than the game allows at first
gamerule max_command_sequence_length 1000000
scoreboard objectives add wl.v dummy
scoreboard objectives add wl.use trigger
scoreboard objectives add wl.made dummy
scoreboard objectives add wl.want dummy
scoreboard players set #90 wl.v 90
scoreboard players set #180 wl.v 180
function wl:gun/load
function wl:undead/load
function wl:power/load
function wl:car/load
function wl:skill/load
function wl:world/load
function wl:raid/load
function wl:nuke/load
function wl:gad/load
function wl:foe/load
function wl:belt/load
function wl:gw/load
function wl:gun/slow_load
function wl:tower/load
