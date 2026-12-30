scoreboard objectives add wl.hp dummy
scoreboard objectives add wl.max dummy
scoreboard objectives add wl.chase dummy
scoreboard objectives add wl.pw dummy
scoreboard objectives add wl.x dummy
scoreboard objectives add wl.y dummy
scoreboard objectives add wl.z dummy
scoreboard objectives add wl.dig dummy
scoreboard objectives add wl.age dummy
scoreboard objectives add wl.dewire minecraft.mined:minecraft.gray_carpet
scoreboard players add #tick wl.v 0
scoreboard objectives add wl.turn dummy
scoreboard players add #turns wl.v 0
function wl:rope/load
execute unless score #horde wl.v matches 1.. store result score #horde wl.v run random value 600..1200
