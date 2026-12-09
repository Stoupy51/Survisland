
#> survisland:awards/build/mannequins
#
# @within	survisland:awards/anim/winner
#

# One mannequin per player of the first winning row, 1.1 block apart and centered on the podium
execute store result storage survisland:awards temp.at.r int 1 run scoreboard players get @n[tag=survisland.awards.name,tag=survisland.awards.win] survisland.awards.row
function survisland:awards/build/mannequins_of with storage survisland:awards temp.at

