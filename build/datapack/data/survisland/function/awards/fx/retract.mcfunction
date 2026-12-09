
#> survisland:awards/fx/retract
#
# @executed	as @e[tag=...,type=block_display]
#
# @within	survisland:awards/anim/outro [ as @e[tag=...,type=block_display] ]
#			survisland:awards/anim/outro [ as @e[tag=survisland.awards.divider] ]
#			survisland:awards/anim/outro [ as @e[tag=survisland.awards.frame] ]
#

# Bars and rails shrink to their left end, the centered divider and frame lines to their middle, flat in both directions so no edge stays drawn
execute unless entity @s[tag=!survisland.awards.divider,tag=!survisland.awards.frame] run data modify entity @s transformation.translation[0] set value 0f
data modify entity @s transformation.scale[0] set value 0f
data modify entity @s transformation.scale[1] set value 0f
data merge entity @s {start_interpolation:0,interpolation_duration:6}

