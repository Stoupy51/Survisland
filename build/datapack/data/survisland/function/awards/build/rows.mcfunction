
#> survisland:awards/build/rows
#
# @within	survisland:awards/build/rows
#			survisland:awards/step/nominees
#

execute if score #r survisland.awards.v >= #k survisland.awards.v run return 0
execute store result storage survisland:awards temp.at.r int 1 run scoreboard players get #r survisland.awards.v
function survisland:awards/build/row with storage survisland:awards temp.at
scoreboard players add #r survisland.awards.v 1
function survisland:awards/build/rows

