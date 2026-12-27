
#> survisland:adventure_zone/list_line
#
# @within	survisland:adventure_zone/add
#			survisland:adventure_zone/add with storage survisland:main new_zone
#			survisland:adventure_zone/list_next with storage survisland:main zones_left[0]
#
# @args		name (string)
#			from (unknown)
#			to (unknown)
#			dimension (unknown)
#
# 				survisland:adventure_zone/list_next
#

$tellraw @s [{"nbt":"SurvislandWarning","storage":"survisland:main","interpret":true},{"text":" $(name)","color":"aqua"},{"text":" : de $(from) à $(to) dans $(dimension)"}]

