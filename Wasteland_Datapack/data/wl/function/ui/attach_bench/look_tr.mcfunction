execute if data storage wl:gun h{tr:"rapid_trigger"} if items block ~ ~ ~ container.22 *[minecraft:custom_data~{uk:"on_rapid_trigger"}] run return 0
execute if data storage wl:gun h{tr:"rapid_trigger"} run function wl:ui/attach_bench/off_rapid_trigger
execute if items block ~ ~ ~ container.22 *[minecraft:custom_data~{ui:1b}] run item replace block ~ ~ ~ container.22 with minecraft:air
execute if items block ~ ~ ~ container.22 *[minecraft:custom_data~{wl:"rapid_trigger"}] run return run function wl:ui/attach_bench/on_rapid_trigger
execute if items block ~ ~ ~ container.22 * run function wl:ui/attach_bench/sort {c:22}
