scoreboard objectives add bw.v dummy
scoreboard objectives add bw.team dummy
scoreboard objectives add bw.state dummy
scoreboard objectives add bw.id dummy
scoreboard objectives add bw.gid dummy
scoreboard objectives add bw.rt dummy
scoreboard objectives add bw.lhit dummy
scoreboard objectives add bw.lht dummy
scoreboard objectives add bw.kills dummy
scoreboard objectives add bw.finals dummy
scoreboard objectives add bw.bedsb dummy
scoreboard objectives add bw.pref dummy
scoreboard objectives add bw.armor dummy
scoreboard objectives add bw.pick dummy
scoreboard objectives add bw.axe dummy
scoreboard objectives add bw.shears dummy
scoreboard objectives add bw.milk dummy
scoreboard objectives add bw.page dummy
scoreboard objectives add bw.bed dummy
scoreboard objectives add bw.sharp dummy
scoreboard objectives add bw.prot dummy
scoreboard objectives add bw.haste dummy
scoreboard objectives add bw.forge dummy
scoreboard objectives add bw.pool dummy
scoreboard objectives add bw.dragon dummy
scoreboard objectives add bw.tr1 dummy
scoreboard objectives add bw.tr2 dummy
scoreboard objectives add bw.tr3 dummy
scoreboard objectives add bw.trcd dummy
scoreboard objectives add bw.alive dummy
scoreboard objectives add bw.dead dummy
scoreboard objectives add bw.rate dummy
scoreboard objectives add bw.erate dummy
scoreboard objectives add bw.capi dummy
scoreboard objectives add bw.capg dummy
scoreboard objectives add bw.ia dummy
scoreboard objectives add bw.ga dummy
scoreboard objectives add bw.ea dummy
scoreboard objectives add bw.fuse dummy
scoreboard objectives add bw.life dummy
scoreboard objectives add bw.exp dummy
scoreboard objectives add bw.deaths deathCount
scoreboard objectives add bw.food food
scoreboard objectives add bw.leave minecraft.custom:minecraft.leave_game
scoreboard objectives add bw.utnt minecraft.used:minecraft.tnt
scoreboard objectives add bw.ufb minecraft.used:minecraft.fire_charge
scoreboard objectives add bw.ugo minecraft.used:minecraft.clay_ball
scoreboard objectives add bw.uto minecraft.used:minecraft.brick
scoreboard objectives add bw.umi minecraft.used:minecraft.milk_bucket
scoreboard objectives add bw.menu trigger
scoreboard objectives add bw.lobby trigger
scoreboard objectives add bw.m1 minecraft.mined:minecraft.red_bed
scoreboard objectives add bw.m2 minecraft.mined:minecraft.blue_bed
scoreboard objectives add bw.m3 minecraft.mined:minecraft.lime_bed
scoreboard objectives add bw.m4 minecraft.mined:minecraft.yellow_bed
scoreboard objectives add bw.m5 minecraft.mined:minecraft.light_blue_bed
scoreboard objectives add bw.m6 minecraft.mined:minecraft.white_bed
scoreboard objectives add bw.m7 minecraft.mined:minecraft.pink_bed
scoreboard objectives add bw.m8 minecraft.mined:minecraft.gray_bed
scoreboard objectives add bw.m9 minecraft.mined:minecraft.orange_bed
scoreboard objectives add bw.m10 minecraft.mined:minecraft.purple_bed
scoreboard objectives add bw.m11 minecraft.mined:minecraft.green_bed
scoreboard objectives add bw.m12 minecraft.mined:minecraft.cyan_bed
scoreboard objectives add bw.m13 minecraft.mined:minecraft.brown_bed
scoreboard objectives add bw.m14 minecraft.mined:minecraft.light_gray_bed
scoreboard objectives add bw.m15 minecraft.mined:minecraft.magenta_bed
scoreboard objectives add bw.m16 minecraft.mined:minecraft.black_bed
scoreboard objectives add bw.side dummy {text:"BED WARS",color:"yellow",bold:true}
scoreboard objectives modify bw.side numberformat blank
team add bw1 "Red"
team modify bw1 color red
team modify bw1 friendlyFire false
team modify bw1 prefix {text:"[R] ",color:"red"}
team add bw2 "Blue"
team modify bw2 color blue
team modify bw2 friendlyFire false
team modify bw2 prefix {text:"[B] ",color:"blue"}
team add bw3 "Green"
team modify bw3 color green
team modify bw3 friendlyFire false
team modify bw3 prefix {text:"[G] ",color:"green"}
team add bw4 "Yellow"
team modify bw4 color yellow
team modify bw4 friendlyFire false
team modify bw4 prefix {text:"[Y] ",color:"yellow"}
team add bw5 "Aqua"
team modify bw5 color aqua
team modify bw5 friendlyFire false
team modify bw5 prefix {text:"[A] ",color:"aqua"}
team add bw6 "White"
team modify bw6 color white
team modify bw6 friendlyFire false
team modify bw6 prefix {text:"[W] ",color:"white"}
team add bw7 "Pink"
team modify bw7 color light_purple
team modify bw7 friendlyFire false
team modify bw7 prefix {text:"[P] ",color:"light_purple"}
team add bw8 "Gray"
team modify bw8 color dark_gray
team modify bw8 friendlyFire false
team modify bw8 prefix {text:"[S] ",color:"dark_gray"}
team add bw9 "Orange"
team modify bw9 color gold
team modify bw9 friendlyFire false
team modify bw9 prefix {text:"[O] ",color:"gold"}
team add bw10 "Purple"
team modify bw10 color dark_purple
team modify bw10 friendlyFire false
team modify bw10 prefix {text:"[V] ",color:"dark_purple"}
team add bw11 "Forest"
team modify bw11 color dark_green
team modify bw11 friendlyFire false
team modify bw11 prefix {text:"[F] ",color:"dark_green"}
team add bw12 "Cyan"
team modify bw12 color dark_aqua
team modify bw12 friendlyFire false
team modify bw12 prefix {text:"[C] ",color:"dark_aqua"}
team add bw13 "Brown"
team modify bw13 color dark_red
team modify bw13 friendlyFire false
team modify bw13 prefix {text:"[N] ",color:"dark_red"}
team add bw14 "Silver"
team modify bw14 color gray
team modify bw14 friendlyFire false
team modify bw14 prefix {text:"[L] ",color:"gray"}
team add bw15 "Magenta"
team modify bw15 color light_purple
team modify bw15 friendlyFire false
team modify bw15 prefix {text:"[M] ",color:"light_purple"}
team add bw16 "Black"
team modify bw16 color dark_blue
team modify bw16 friendlyFire false
team modify bw16 prefix {text:"[K] ",color:"dark_blue"}
execute unless score #state bw.v matches 0.. run scoreboard players set #state bw.v 0
execute unless score #size bw.v matches 1.. run scoreboard players set #size bw.v 1
execute unless data storage bw:cfg theme run data merge storage bw:cfg {theme:"sakura",pick:"random"}
execute unless data storage bw:cfg lpick run data merge storage bw:cfg {lay:"classic",lpick:"classic"}
scoreboard players set #20 bw.v 20
scoreboard players set #60 bw.v 60
team add bwcart
team modify bwcart collisionRule never
scoreboard players set #t bw.v 0
tellraw @a ["",{text:"[Bed Wars] ",color:"red",bold:true},{text:"Loaded. ",color:"gray"},{text:"[Open menu]",color:"green",click_event:{action:"run_command",command:"trigger bw.menu set 1"}},{text:"  First time? An operator runs /function bw:lobby",color:"gray"}]
