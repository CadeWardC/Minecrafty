scoreboard objectives add wl.mt dummy
scoreboard objectives add wl.mv dummy
scoreboard objectives add wl.fl dummy
scoreboard objectives add wl.bar dummy
scoreboard objectives add wl.stage dummy
scoreboard objectives add wl.left dummy
scoreboard objectives add wl.wave dummy
scoreboard objectives add wl.hearts dummy
scoreboard objectives add wl.pack dummy
bossbar add wl:b0 {"text": "Boss", "color": "red"}
bossbar set wl:b0 color red
bossbar set wl:b0 visible false
bossbar add wl:b1 {"text": "Boss", "color": "red"}
bossbar set wl:b1 color red
bossbar set wl:b1 visible false
bossbar add wl:b2 {"text": "Boss", "color": "red"}
bossbar set wl:b2 color red
bossbar set wl:b2 visible false
bossbar add wl:b3 {"text": "Boss", "color": "red"}
bossbar set wl:b3 color red
bossbar set wl:b3 visible false
scoreboard players add #summoned wl.v 0
scoreboard players add #foe wl.v 0
