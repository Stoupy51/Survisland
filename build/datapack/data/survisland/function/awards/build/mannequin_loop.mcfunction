
#> survisland:awards/build/mannequin_loop
#
# @within	survisland:awards/build/mannequins_of
#			survisland:awards/build/mannequin_loop
#

execute unless data storage survisland:awards temp.heads[0] run return 0
data modify storage survisland:awards temp.h.mc set from storage survisland:awards temp.heads[0]
execute store result storage survisland:awards temp.h.u float 0.001 run scoreboard players get #u survisland.awards.v
function survisland:awards/build/mannequin with storage survisland:awards temp.h
data remove storage survisland:awards temp.heads[0]
scoreboard players add #u survisland.awards.v 1100
function survisland:awards/build/mannequin_loop

