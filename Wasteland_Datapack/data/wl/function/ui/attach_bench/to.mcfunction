$execute unless items block ~ ~ ~ container.$(s) * run return run function wl:ui/copy {c:$(c),s:$(s)}
$execute if items block ~ ~ ~ container.$(s) *[minecraft:custom_data~{ui:1b}] run return run function wl:ui/swap {c:$(c),s:$(s)}
$function wl:ui/back {c:$(c)}
