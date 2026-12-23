scoreboard players set #t bw.v 0
effect give @a[tag=bw.in,scores={bw.state=0}] resistance 3 4 true
effect give @a[tag=bw.in,scores={bw.state=0}] saturation 3 0 true
execute if score #state bw.v matches 2 run function bw:start/countdown
execute if score #state bw.v matches 3 run function bw:second_game
execute if score #state bw.v matches 4 run function bw:game/ending
