
#> survisland:adventure_zone/list_line
#
# @within			survisland:adventure_zone/add
#					survisland:adventure_zone/list_next
#

$tellraw @s [{"nbt":"SurvislandWarning","storage":"survisland:main","interpret":true},{"text":" $(name)","color":"aqua"},{"text":" : de $(from) à $(to) dans $(dimension)"}]
