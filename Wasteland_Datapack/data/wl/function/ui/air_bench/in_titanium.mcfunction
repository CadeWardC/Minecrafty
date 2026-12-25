$execute unless items block ~ ~ ~ container.23 * run return run function wl:ui/copy {c:$(c),s:23}
$execute unless items block ~ ~ ~ container.23 *[minecraft:custom_data~{wl:"titanium"}] run return run function wl:ui/back {c:$(c)}
execute store result score #n wl.v if items block ~ ~ ~ container.23 *
$execute store result score #m wl.v if items block ~ ~ ~ container.$(c) *
scoreboard players operation #m wl.v += #n wl.v
scoreboard players operation #n wl.v = #m wl.v
execute if score #n wl.v matches 64.. run scoreboard players set #n wl.v 64
scoreboard players operation #m wl.v -= #n wl.v
function wl:ui/count {c:23}
scoreboard players operation #n wl.v = #m wl.v
$execute if score #n wl.v matches ..0 run return run item replace block ~ ~ ~ container.$(c) with minecraft:air
$function wl:ui/count {c:$(c)}
$function wl:ui/back {c:$(c)}
