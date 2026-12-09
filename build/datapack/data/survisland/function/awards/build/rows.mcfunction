
#> survisland:awards/build/rows
#
# @executed	as the player & at current position
#
# @within	survisland:awards/step/nominees
#			survisland:awards/build/rows
#

execute if score #r survisland.awards.v >= #k survisland.awards.v run return 0
execute store result storage survisland:awards temp.at.r int 1 run scoreboard players get #r survisland.awards.v
function survisland:awards/build/row with storage survisland:awards temp.at
scoreboard players add #r survisland.awards.v 1
function survisland:awards/build/rows

