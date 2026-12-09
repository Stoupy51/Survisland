
#> survisland:awards/build/heads
#
# @within	survisland:awards/build/heads
#			survisland:awards/build/row
#

# Prepends one skin head per player of the row to its label
execute unless data storage survisland:awards temp.heads[0] run return 0
data modify storage survisland:awards temp.h.mc set from storage survisland:awards temp.heads[0]
function survisland:awards/build/head with storage survisland:awards temp.h
data remove storage survisland:awards temp.heads[0]
function survisland:awards/build/heads

