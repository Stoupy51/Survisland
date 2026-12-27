
#> survisland:adventure_zone/remove
#
# @executed	as the admin
#
# @within	(public)
#
# @args		name (unknown)
#
# @description		function survisland:adventure_zone/remove {name:"spawn"}
#

$execute store success score #removed survisland.data run data remove storage survisland:main adventure_zones[{name:"$(name)"}]
$execute if score #removed survisland.data matches 0 run return run tellraw @s {"text":"Aucune zone d'aventure nommée $(name)","color":"red"}
$tellraw @s [{"nbt":"SurvislandWarning","storage":"survisland:main","interpret":true},{"text":" Zone d'aventure $(name) supprimée"}]

