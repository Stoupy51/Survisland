
#> survisland:awards/show_current
#
# @executed	as the player & at current position
#
# @within	survisland:awards/next
#			survisland:awards/prev
#			survisland:awards/anim/outro_end
#

execute store result storage survisland:awards temp.at.i int 1 run scoreboard players get #award survisland.awards.v
function survisland:awards/show with storage survisland:awards temp.at

