scoreboard players set #w wl.v 90
scoreboard players operation #dmg wl.v *= #w wl.v
scoreboard players operation #dmg wl.v /= #100 wl.v
scoreboard players set #w wl.v 20
scoreboard players operation #noise wl.v *= #w wl.v
scoreboard players operation #noise wl.v /= #100 wl.v
data modify storage wl:gun s.sound set value "silenced"
