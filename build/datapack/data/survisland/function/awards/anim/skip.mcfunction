
#> survisland:awards/anim/skip
#
# @executed	as the player & at current position
#
# @within	survisland:awards/prev
#			survisland:awards/anim/skip
#

# Plays the running animation to its end within this tick, with no interpolation left for the client to play
function survisland:awards/anim/tick
execute if score #anim survisland.awards.v matches 1.. run return run function survisland:awards/anim/skip
execute as @e[tag=survisland.awards.ui,type=!mannequin] run data merge entity @s {interpolation_duration:0}

