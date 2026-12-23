tag @a remove bw.src
execute as @a[tag=bw.in] if score @s bw.id = #oid bw.v run tag @s add bw.src
