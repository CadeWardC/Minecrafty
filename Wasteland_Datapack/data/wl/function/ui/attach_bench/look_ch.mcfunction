execute if data storage wl:gun h{ch:"lucky_charm"} if items block ~ ~ ~ container.14 *[minecraft:custom_data~{uk:"on_lucky_charm"}] run return 0
execute if data storage wl:gun h{ch:"lucky_charm"} run function wl:ui/attach_bench/off_lucky_charm
execute if items block ~ ~ ~ container.14 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.14 with minecraft:air
execute if items block ~ ~ ~ container.14 *[minecraft:custom_data~{wl:"lucky_charm"}] run return run function wl:ui/attach_bench/on_lucky_charm
execute if items block ~ ~ ~ container.14 * run function wl:ui/attach_bench/sort {c:14}
