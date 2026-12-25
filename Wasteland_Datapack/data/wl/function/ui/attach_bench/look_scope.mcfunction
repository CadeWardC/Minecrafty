execute if data storage wl:gun h{scope:"red_dot"} if items block ~ ~ ~ container.3 *[minecraft:custom_data~{uk:"on_red_dot"}] run return 0
execute if data storage wl:gun h{scope:"scope"} if items block ~ ~ ~ container.3 *[minecraft:custom_data~{uk:"on_scope"}] run return 0
execute if data storage wl:gun h{scope:"sniper"} if items block ~ ~ ~ container.3 *[minecraft:custom_data~{uk:"on_sniper"}] run return 0
execute if data storage wl:gun h{scope:"red_dot"} run function wl:ui/attach_bench/off_red_dot
execute if data storage wl:gun h{scope:"scope"} run function wl:ui/attach_bench/off_scope
execute if data storage wl:gun h{scope:"sniper"} run function wl:ui/attach_bench/off_sniper
execute if items block ~ ~ ~ container.3 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.3 with minecraft:air
execute if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"red_dot"}] run return run function wl:ui/attach_bench/on_red_dot
execute if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"scope"}] run return run function wl:ui/attach_bench/on_scope
execute if items block ~ ~ ~ container.3 *[minecraft:custom_data~{wl:"sniper"}] run return run function wl:ui/attach_bench/on_sniper
execute if items block ~ ~ ~ container.3 * run function wl:ui/attach_bench/sort {c:3}
