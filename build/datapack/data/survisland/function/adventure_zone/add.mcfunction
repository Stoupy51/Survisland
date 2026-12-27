
#> survisland:adventure_zone/add
#
# @executed	as the admin,standing in the dimension of the zone
#
# @within	(public)
#
# @args		name (unknown)
#			from (unknown)
#			to (unknown)
#
# @description		Adds an adventure zone, or replaces the one of the same name :
# 				function survisland:adventure_zone/add {name:"spawn",from:[x,y,z],to:[x,y,z]}
#

# The zone takes the dimension of whoever adds it
execute unless entity @s[type=player] run return run say [Survisland] Un joueur doit ajouter la zone, pour lui donner sa dimension.

$data modify storage survisland:main new_zone set value {name:"$(name)",from:$(from),to:$(to)}
execute unless data storage survisland:main new_zone.from[2] run return run tellraw @s {"text":"\"from\" attend trois coordonnées : [x,y,z]","color":"red"}
execute unless data storage survisland:main new_zone.to[2] run return run tellraw @s {"text":"\"to\" attend trois coordonnées : [x,y,z]","color":"red"}
data modify storage survisland:main new_zone.dimension set from entity @s Dimension

# A selector takes one corner and the way to the other one, negative included
execute store result storage survisland:main new_zone.x int 1 store result score #x survisland.data run data get storage survisland:main new_zone.from[0]
execute store result score #dx survisland.data run data get storage survisland:main new_zone.to[0]
execute store result storage survisland:main new_zone.dx int 1 run scoreboard players operation #dx survisland.data -= #x survisland.data
execute store result storage survisland:main new_zone.y int 1 store result score #y survisland.data run data get storage survisland:main new_zone.from[1]
execute store result score #dy survisland.data run data get storage survisland:main new_zone.to[1]
execute store result storage survisland:main new_zone.dy int 1 run scoreboard players operation #dy survisland.data -= #y survisland.data
execute store result storage survisland:main new_zone.z int 1 store result score #z survisland.data run data get storage survisland:main new_zone.from[2]
execute store result score #dz survisland.data run data get storage survisland:main new_zone.to[2]
execute store result storage survisland:main new_zone.dz int 1 run scoreboard players operation #dz survisland.data -= #z survisland.data

$data remove storage survisland:main adventure_zones[{name:"$(name)"}]
data modify storage survisland:main adventure_zones append from storage survisland:main new_zone
function survisland:adventure_zone/list_line with storage survisland:main new_zone

