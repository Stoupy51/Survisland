
#> survisland:adventure_zone/list
#
# @executed	as the admin
#
# @within	(public)
#
# @description		Lists the adventure zones added by command
#

execute unless data storage survisland:main adventure_zones[0] run return run tellraw @s {"text":"Aucune zone d'aventure","color":"yellow"}
data modify storage survisland:main zones_left set from storage survisland:main adventure_zones
function survisland:adventure_zone/list_next

