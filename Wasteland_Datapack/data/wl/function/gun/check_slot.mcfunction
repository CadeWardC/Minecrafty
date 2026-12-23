# another hotbar slot was picked: stop aiming and reloading
execute store result score #slot wl.v run data get entity @s SelectedItemSlot
execute unless score #slot wl.v = @s wl.slot run function wl:gun/stop
