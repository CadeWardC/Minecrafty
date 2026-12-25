$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"propeller"}] run return run function wl:ui/air_bench/in_propeller {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"rotor"}] run return run function wl:ui/air_bench/in_rotor {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"engine"}] run return run function wl:ui/air_bench/in_engine {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"turbine"}] run return run function wl:ui/air_bench/in_turbine {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"control_panel"}] run return run function wl:ui/air_bench/in_control_panel {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"chassis"}] run return run function wl:ui/air_bench/in_chassis {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"wing"}] run return run function wl:ui/air_bench/in_wing {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"landing_gear"}] run return run function wl:ui/air_bench/in_landing_gear {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"battery"}] run return run function wl:ui/air_bench/in_battery {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"steel"}] run return run function wl:ui/air_bench/in_steel {c:$(c)}
$execute if items block ~ ~ ~ container.$(c) *[minecraft:custom_data~{wl:"titanium"}] run return run function wl:ui/air_bench/in_titanium {c:$(c)}
$function wl:ui/back {c:$(c)}
