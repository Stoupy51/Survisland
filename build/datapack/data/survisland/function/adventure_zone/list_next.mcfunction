
#> survisland:adventure_zone/list_next
#
# @within	survisland:adventure_zone/list
#			survisland:adventure_zone/list_next
#

function survisland:adventure_zone/list_line with storage survisland:main zones_left[0]
data remove storage survisland:main zones_left[0]
execute if data storage survisland:main zones_left[0] run function survisland:adventure_zone/list_next

