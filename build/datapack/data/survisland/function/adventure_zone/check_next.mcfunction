
#> survisland:adventure_zone/check_next
#
# @within	survisland:adventure_zone/second
#			survisland:adventure_zone/check_next
#

function survisland:adventure_zone/check_box with storage survisland:main zones_left[0]
data remove storage survisland:main zones_left[0]
execute if data storage survisland:main zones_left[0] run function survisland:adventure_zone/check_next

