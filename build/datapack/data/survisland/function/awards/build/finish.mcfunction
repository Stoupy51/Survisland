
#> survisland:awards/build/finish
#
# @executed	as the player & at current position
#
# @within	survisland:awards/build/header
#			survisland:awards/build/row
#			survisland:awards/fx/shine
#

execute as @e[tag=survisland.awards.new] run data modify entity @s Rotation set from entity @n[type=marker,tag=survisland.awards.anchor] Rotation
tag @e[tag=survisland.awards.new] remove survisland.awards.new

